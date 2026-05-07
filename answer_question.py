"""Core answer_question logic.

Pipeline:
  1. Validate/normalize variant (VariantValidator)
  2. Retrieve from multiple sources in parallel
  3. Assemble context with citations
  4. LLM reasoning (Claude) → structured JSON output
"""
from __future__ import annotations

import os
import time
from typing import Any


def answer_question(task: dict[str, Any]) -> dict[str, Any]:
    task_id = task.get("id", "unknown")
    patient = task.get("patient", {})
    question = task.get("question", {})

    genotype = patient.get("genotype", [])
    category = question.get("category", "")
    prompt = question.get("prompt", "")
    answer_format = question.get("answer_format", "string_match")

    # MVP stub — replace with real retrieval + LLM call.
    evidence = []
    response = _stub_response(answer_format)

    # TODO: parallel retrieval based on category
    # if category == "Clinical_Trials":
    #     evidence += clinical_trials.search(genotype, patient.get("clinical_context", ""))
    # if category in ("Established_Targeted", "Established_Supportive"):
    #     evidence += genereviews.fetch(genotype)
    # evidence += clinvar.lookup_variant(genotype)
    # evidence += pubmed.search_variant(genotype, prompt)

    # TODO: call Claude with assembled context
    # response = call_claude(prompt, evidence, answer_format)

    return {
        "id": task_id,
        "response": response,
        "evidence": evidence or [{
            "source": "https://aitxchallenge.org",
            "time_accessed": int(time.time()),
            "justification": "Stub response — pipeline not yet wired."
        }]
    }


def _stub_response(answer_format: str) -> str:
    return {
        "binary": "No",
        "multiple_choice": "None",
        "numeric_match": "0",
        "string_match": "Unknown"
    }.get(answer_format, "Unknown")


def call_claude(prompt: str, evidence: list[dict], answer_format: str) -> str:
    """Placeholder for Claude API call. Wire up in week 2."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return _stub_response(answer_format)
    # from anthropic import Anthropic
    # client = Anthropic(api_key=api_key)
    # ...
    return _stub_response(answer_format)
