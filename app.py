"""AITX Challenge Phase 1 — HF Space entry point.

Exposes /answer_question via Gradio's API. Validator-compatible.
"""
import gradio as gr

from answer_question import answer_question


def api_answer_question(payload: dict) -> dict:
    return answer_question(payload)


with gr.Blocks(title="AITX Phase 1 — JV USP") as demo:
    gr.Markdown("# AITX Challenge Phase 1\n\nEndpoint: `/answer_question`")

    with gr.Row():
        inp = gr.JSON(label="Input task", value={
            "id": "AITX-00001",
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
        })
        out = gr.JSON(label="Output")

    btn = gr.Button("Run answer_question")
    btn.click(api_answer_question, inputs=inp, outputs=out, api_name="answer_question")


if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
