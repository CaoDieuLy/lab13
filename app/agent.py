from __future__ import annotations

import os
import time
from dataclasses import dataclass

from . import metrics
from .mock_llm import FakeLLM
from .mock_rag import retrieve
from .pii import summarize_text
from .tracing import langfuse_context, observe


@dataclass
class AgentResult:
    answer: str
    latency_ms: int
    tokens_in: int
    tokens_out: int
    cost_usd: float
    quality_score: float
    model: str


class LabAgent:
    def __init__(self, model: str = "claude-sonnet-4-5") -> None:
        self.model = model
        self.optimized_model = os.getenv("CHEAP_MODEL_NAME", "claude-haiku-3-5")
        self._cost_optimization_enabled = os.getenv("COST_OPTIMIZATION", "false").lower() == "true"
        self._llms: dict[str, FakeLLM] = {model: FakeLLM(model=model)}

    @property
    def cost_optimization_enabled(self) -> bool:
        return self._cost_optimization_enabled

    def set_cost_optimization(self, enabled: bool) -> None:
        self._cost_optimization_enabled = enabled

    def selected_model_for(self, feature: str, message: str) -> str:
        if self._cost_optimization_enabled and self._should_route_to_cheaper_model(feature, message):
            return self.optimized_model
        return self.model

    @observe(as_type="generation")
    def run(
        self,
        user_id: str,
        feature: str,
        session_id: str,
        message: str,
        selected_model: str | None = None,
    ) -> AgentResult:
        started = time.perf_counter()
        runtime_model = selected_model or self.selected_model_for(feature, message)
        llm = self._llm_for(runtime_model)

        docs = retrieve(message)
        prompt = self._build_prompt(feature, docs, message)
        response = llm.generate(prompt)
        quality_score = self._heuristic_quality(message, response.text, docs)
        latency_ms = int((time.perf_counter() - started) * 1000)
        cost_usd = self._estimate_cost(response.usage.input_tokens, response.usage.output_tokens, runtime_model)

        langfuse_context.update_current_generation(
            model=runtime_model,
            metadata={
                "doc_count": len(docs),
                "query_preview": summarize_text(message),
                "session_id": session_id,
                "feature": feature,
                "cost_optimization_enabled": self._cost_optimization_enabled,
            },
            usage_details={"input": response.usage.input_tokens, "output": response.usage.output_tokens},
            cost_details={"total": cost_usd},
        )

        metrics.record_request(
            latency_ms=latency_ms,
            cost_usd=cost_usd,
            tokens_in=response.usage.input_tokens,
            tokens_out=response.usage.output_tokens,
            quality_score=quality_score,
        )

        return AgentResult(
            answer=response.text,
            latency_ms=latency_ms,
            tokens_in=response.usage.input_tokens,
            tokens_out=response.usage.output_tokens,
            cost_usd=cost_usd,
            quality_score=quality_score,
            model=runtime_model,
        )

    def _llm_for(self, model: str) -> FakeLLM:
        if model not in self._llms:
            self._llms[model] = FakeLLM(model=model)
        return self._llms[model]

    def _build_prompt(self, feature: str, docs: list[str], message: str) -> str:
        if self._cost_optimization_enabled:
            compact_docs = docs[:1]
            compact_question = summarize_text(message, max_len=120)
            return f"Feature={feature}\nDocs={compact_docs}\nQuestion={compact_question}"
        return f"Feature={feature}\nDocs={docs}\nQuestion={message}"

    def _estimate_cost(self, tokens_in: int, tokens_out: int, model: str) -> float:
        pricing_per_million = {
            "claude-sonnet-4-5": (3.0, 15.0),
            "claude-haiku-3-5": (1.0, 5.0),
        }
        input_price, output_price = pricing_per_million.get(model, pricing_per_million["claude-sonnet-4-5"])
        input_cost = (tokens_in / 1_000_000) * input_price
        output_cost = (tokens_out / 1_000_000) * output_price
        return round(input_cost + output_cost, 6)

    def _should_route_to_cheaper_model(self, feature: str, message: str) -> bool:
        # Quy tac don gian de demo cost optimization trong lab.
        short_or_summary = len(message) <= 240 or feature == "summary"
        return short_or_summary

    def _heuristic_quality(self, question: str, answer: str, docs: list[str]) -> float:
        score = 0.5
        if docs:
            score += 0.2
        if len(answer) > 40:
            score += 0.1
        if question.lower().split()[0:1] and any(token in answer.lower() for token in question.lower().split()[:3]):
            score += 0.1
        if "[REDACTED" in answer:
            score -= 0.2
        return round(max(0.0, min(1.0, score)), 2)
