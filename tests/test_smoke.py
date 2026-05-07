from answer_question import answer_question


def test_smoke_binary():
    task = {
        "id": "AITX-TEST-001",
        "patient": {
            "genotype": [{
                "gene": "RPE65",
                "transcript": "NM_000329.3",
                "variant_cdna": "c.331C>T",
                "variant_protein": "p.(Arg111Cys)",
                "zygosity": "homozygous"
            }],
            "clinical_context": "11-year-old with LCA2."
        },
        "question": {
            "category": "Established_Targeted",
            "answer_format": "binary",
            "prompt": "Is this patient eligible for voretigene neparvovec? Yes/No.",
            "date_submitted": "2026-05-07"
        }
    }
    out = answer_question(task)
    assert out["id"] == "AITX-TEST-001"
    assert "response" in out
    assert "evidence" in out
    assert isinstance(out["evidence"], list)
