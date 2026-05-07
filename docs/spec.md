# Challenge I/O Spec

Quoted from https://aitxchallenge.org/models/ and the Phase 1 task description.
This is the **authoritative contract** the validator checks against.

## Input

```json
{
  "id": "AITX-00123",
  "patient": {
    "genotype": [
      {
        "gene": "CFTR",
        "transcript": "NM_000492.4",
        "variant_cdna": "c.1521_1523del",
        "variant_protein": "p.Phe508del",
        "zygosity": "homozygous"
      }
    ],
    "clinical_context": "A 15-year-old male with cystic fibrosis..."
  },
  "question": {
    "category": "Established_Targeted",
    "answer_format": "binary",
    "prompt": "Is the c.1521_1523del (F508del) variant eligible for treatment with Trikafta? Respond with \"Yes\" or \"No\".",
    "date_submitted": "2024-12-10"
  }
}
```

### Field types

- `id` — string, unique. **Echo back unchanged in output.**
- `patient.genotype` — array of variant objects.
  - `gene` — HGNC symbol.
  - `transcript` — RefSeq (`NM_*`) or Ensembl (`ENST*`).
  - `variant_cdna` — HGVS c. notation.
  - `variant_protein` — HGVS p. notation.
  - `zygosity` — `heterozygous` | `homozygous` | `hemizygous`.
- `patient.clinical_context` — free text.
- `question.category` — one of:
  - `Established_Targeted`
  - `Established_Supportive`
  - `Clinical_Trials`
  - `Drug_Development_and_Repurposing`
  - `Variant_Assessment`
- `question.answer_format` — one of `binary` | `multiple_choice` | `numeric_match` | `string_match`.
- `question.prompt` — full question text.
- `question.date_submitted` — ISO date.

## Output

```json
{
  "id": "AITX-00123",
  "response": "Yes",
  "evidence": [
    {
      "source": "https://www.nature.com/articles/s41434-022-00347-0",
      "time_accessed": 1749151852,
      "justification": "Trikafta was approved by the FDA in 2019..."
    }
  ]
}
```

### Output rules

- `id` must equal the input `id`.
- `response` must match `answer_format`:
  - `binary` → "Yes" or "No"
  - `multiple_choice` → one option from the prompt
  - `numeric_match` → a number string (e.g. "0.1")
  - `string_match` → concise short answer (drug name, gene symbol, etc.)
- `evidence` — array of 1+ objects. Auto-scoring uses `response` only; `evidence` is
  reviewed by judges and provides factual grounding.
- `justification` — ≤500 characters, plain English.
- `time_accessed` — Unix epoch UTC integer.

## Five categories at a glance

| Category | What it tests |
|---|---|
| `Established_Targeted` | Approved gene/molecular therapies for the diagnosis (e.g. Trikafta, Luxturna, Lumasiran) |
| `Established_Supportive` | Approved supportive/symptomatic therapies (e.g. ascorbic acid in EDS) |
| `Clinical_Trials` | Trial existence, eligibility (NCT IDs, inclusion/exclusion criteria) |
| `Drug_Development_and_Repurposing` | Mechanism-matching drugs, GoF vs LoF logic |
| `Variant_Assessment` | NMD prediction, exon length, domain location, severity classification |

## API contract for HF Space

The Space must expose a Gradio `api_name="answer_question"` endpoint (or equivalent
FastAPI route) callable as:

```python
import gradio_client
client = gradio_client.Client("https://huggingface.co/spaces/<your>/<space>")
result = client.predict(input_task, api_name="/answer_question")
```

Validator confirms:
1. Endpoint reachable.
2. Returns valid JSON matching output schema.
3. Handles all five categories and all four answer formats.
4. Echoes input `id`.
