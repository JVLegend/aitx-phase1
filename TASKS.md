# TASKS — AITX Phase 1

Prioritized next steps. Top of the list = next thing to do.

## Now (week 1-2)

- [ ] Wire Anthropic Claude call in `answer_question.py` (`call_claude` is a stub).
      Use `claude-sonnet-4-6`. Output must be JSON with `response` + `evidence`.
- [ ] Add prompt template in `prompts/answer_question.md`. Use the 12 example
      Q&A from `docs/spec.md` as few-shot.
- [ ] Wire the four retrievers into `answer_question.py`. Run them in parallel
      with `concurrent.futures.ThreadPoolExecutor`.
- [ ] Pull the official dev validator dataset from HF (`aitxchallenge/...`) and
      score the current pipeline. Establish baseline accuracy.
- [ ] Cache Entrez calls with `diskcache` keyed on `(db, term)`.

## Next (week 3-4)

- [ ] Add `retrievers/variant_validator.py` — POST to https://rest.variantvalidator.org
      to normalize HGVS notation before lookups.
- [ ] Add `retrievers/omim.py` (requires academic API key — verify USP has one).
- [ ] Add `retrievers/drugbank.py` or fall back to DGIdb (free).
- [ ] Add `retrievers/fda_labels.py` — FDA drugsatfda API for label-based questions.
- [ ] Add a reranker over retrieved evidence using BGE-M3 or MedCPT
      (CPU-friendly small model OK on Mac; on 5090 use the larger MedCPT).

## Then (week 5-6, RTX 5090)

- [ ] Build training dataset: dev set + Phase 0 contributed questions + synthetic
      questions from GeneReviews chunks. Format as instruction-following pairs.
- [ ] QLoRA fine-tune MedGemma-4B-multimodal or BioMistral-7B with `unsloth` or
      `trl` SFTTrainer. 3-5 epochs, batch 4, LR 2e-4. Save adapter to HF.
- [ ] Evaluate fine-tuned model on dev set. If it beats stock model, package as
      Tier 1 submission.

## Final (week 7-8)

- [ ] Two HF Spaces — one Tier 3 (Claude), one Tier 1 (fine-tuned).
      Both expose identical `/answer_question`.
- [ ] Submit both via https://huggingface.co/spaces/aitxchallenge/aitxchallenge_submission.
- [ ] Buffer week for evaluator failures and re-submission.

## Out of scope

- Fine-tuning a 70B model (Tier 2). Not enough time, not enough VRAM gain.
- Building our own knowledge graph. Use the existing public sources.
- Custom training data labeling beyond what the dev set + Phase 0 questions provide.
