# CLAUDE.md — AITX Phase 1

Instructions for Claude Code working on this repository.

## What this is

Submission to **SAIL AI-Tx Challenge Phase 1** (https://aitxchallenge.org/models/).
A Hugging Face Space exposing a `/answer_question` API that takes a patient genetic
diagnosis + clinical question and returns a structured answer with evidence.

**Deadline: 30 June 2026.**
**Author: Joao Victor Dias (USP) — jvictordias@usp.br**

## Strategy

Dual-track submission:

- **Tier 3 (Unrestricted) — primary.** Claude Sonnet 4.6 via Anthropic API + multi-source
  retrieval pipeline. Most of the engineering effort goes here.
- **Tier 1 (Small) — secondary.** Fine-tuned MedGemma-4B or BioMistral-7B (QLoRA) running
  on the same retrieval pipeline. Trained on the **RTX 5090 (Blackwell, 32 GB VRAM)** and
  served via HF Space CPU inference.

The retrieval pipeline is shared between tiers — only the final reasoning LLM swaps.

## Hardware context

You may be running on one of these. Check `nvidia-smi` to know which.

- **Mac M2** (the dev box) — no GPU work; Anthropic API + retrievers only.
- **RTX 5090, Blackwell, 32 GB VRAM** — used for fine-tuning the Tier 1 model and for
  local inference during evaluation. Requires **CUDA 12.8+** and **PyTorch 2.5+ (or
  nightly with `cu128` wheels)**. `sm_120` is the compute capability.
- **DGX A100** — available but **not used for this project by default**. Reserved for the
  parent SmartSepsis project. Touch only if 5090 is busy.

## File-by-file status

| File | Status | What's there |
|---|---|---|
| `app.py` | ✅ working stub | Gradio Space, exposes `/answer_question` via api_name |
| `answer_question.py` | ⚠️ stub | Returns canned response; LLM call is a placeholder |
| `retrievers/clinical_trials.py` | ✅ implemented | Calls ClinicalTrials.gov v2 |
| `retrievers/clinvar.py` | ✅ implemented | Calls Entrez `clinvar` db |
| `retrievers/genereviews.py` | ✅ implemented | Calls Entrez `books` db |
| `retrievers/pubmed.py` | ✅ implemented | Calls Entrez `pubmed` db |
| `tests/test_smoke.py` | ✅ passing | Without external deps |
| `docs/spec.md` | ✅ reference | Challenge I/O spec, copy from challenge site |

What's missing and where to start: see `TASKS.md`.

## Coding conventions

- Python 3.11+
- Type hints everywhere (`from __future__ import annotations` at top of each file)
- No frameworks bigger than Gradio + Anthropic + Biopython + requests
- Errors in retrievers must **not** bubble — catch and return `[]`. The challenge
  evaluator expects responses, not 500s.
- All evidence dicts must have `source` (URL), `time_accessed` (Unix int), `justification`
  (≤500 chars). This is a hard contract from the challenge spec.
- Cache aggressively with `diskcache` — Entrez has rate limits and the dev set has
  repeated genes.

## Don't

- Don't add tests beyond smoke tests until the LLM call is wired. Premature tests on
  stubs don't catch anything.
- Don't add an ORM, a config framework, or any dependency injection. This is a small
  surface — keep it flat.
- Don't fine-tune on the 5090 before the retrieval pipeline is proven on the dev set
  with Claude. The Tier 1 submission only makes sense if Tier 3 is already strong.
- Don't fetch the dev set into the repo — it's private. Pull it from
  `huggingface.co/datasets/aitxchallenge/...` at runtime.

## Authoritative reference

- Challenge home: https://aitxchallenge.org
- Phase 1 spec: https://aitxchallenge.org/models/
- I/O format: see `docs/spec.md`
- Submit URL: https://huggingface.co/spaces/aitxchallenge/aitxchallenge_submission
- Dev validator dataset: AI-Tx Challenge Phase 1 Model Validator (HF)
