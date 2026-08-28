---
title: AITX Phase 1 Submission
emoji: 🧬
colorFrom: indigo
colorTo: pink
sdk: gradio
sdk_version: 4.44.0
app_file: app.py
pinned: false
license: mit
---

# AITX Challenge Phase 1 — JV USP submission

Hugging Face Space exposing `/answer_question` for the SAIL AI-Tx Challenge.

- **Tier:** 3 (Unrestricted) — primary submission via Anthropic Claude API + retrieval
- **Tier:** 1 (Small) — secondary submission with fine-tuned MedGemma-4B (RTX 5090 local fine-tune)

## Endpoint

`POST /answer_question`

**Input:**
```json
{
  "id": "AITX-00123",
  "patient": { "genotype": [...], "clinical_context": "..." },
  "question": { "category": "...", "answer_format": "...", "prompt": "...", "date_submitted": "..." }
}
```

**Output:**
```json
{
  "id": "AITX-00123",
  "response": "Yes",
  "evidence": [
    { "source": "https://...", "time_accessed": 1749151852, "justification": "..." }
  ]
}
```

## Local dev

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...
export NCBI_API_KEY=...
python app.py
```

## Submit to challenge

https://huggingface.co/spaces/aitxchallenge/aitxchallenge_submission
<!-- MIGRACAO_HD_EXTERNO_SUPERJV -->

## Armazenamento local

Tags: #Tecnologia #MacMini #Arquivo

Este projeto foi migrado em 2026-07-09 para o HD externo do Mac mini.

- Caminho principal: `/Volumes/Karine HD Externo/Dados_JV/Projetos_GitHub/aitx-phase1`
- Caminho legado preservado por symlink: `/Users/iaparamedicos/Documents/GitHub/aitx-phase1`

