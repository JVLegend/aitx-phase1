# Setup

## Mac M2 (dev box)

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # then edit with real keys
pytest tests/ -v
python app.py  # http://localhost:7860
```

## RTX 5090 (Linux, fine-tune box)

The 5090 is Blackwell architecture, **compute capability sm_120**. It needs
**CUDA 12.8 or newer** and a PyTorch build with `cu128` wheels.

```bash
# 1. Verify driver and CUDA
nvidia-smi  # driver should be 560+ for CUDA 12.8
nvcc --version

# 2. Python env
python3.11 -m venv .venv
source .venv/bin/activate

# 3. PyTorch with cu128 (nightly until stable lands)
pip install --pre torch torchvision torchaudio \
  --index-url https://download.pytorch.org/whl/nightly/cu128

# 4. Project deps + fine-tune extras
pip install -r requirements.txt
pip install -r requirements-finetune.txt  # add when fine-tune scripts land

# 5. Verify GPU is visible
python -c "import torch; print(torch.cuda.is_available(), torch.cuda.get_device_name())"

# 6. Sanity check before any heavy run
pytest tests/ -v
```

### Fine-tuning notes for 5090

- 32 GB VRAM fits MedGemma-4B fp16 with batch 8 comfortably; QLoRA on 4-bit fits
  BioMistral-7B with batch 4.
- Use `unsloth` (fastest QLoRA on Blackwell) or `trl` SFTTrainer.
- Save adapters to `outputs/<run_id>/` and push the merged model to HF when ready.
- Don't fine-tune until the Tier 3 retrieval pipeline is scoring well on the dev
  set — see `TASKS.md`.

## Secrets

Two are required for full functionality:

- `ANTHROPIC_API_KEY` — for Tier 3 LLM calls.
- `NCBI_API_KEY` — Entrez rate limits jump from 3/s to 10/s with a key.
  Get one free at https://www.ncbi.nlm.nih.gov/account/.

Add them to `.env` locally and as **HF Space secrets** when deploying:

```
HF Space → Settings → Variables and secrets → Add
```

## Running tests

```bash
pytest tests/ -v
```

Smoke test passes without any external deps installed (lazy imports). Full retrieval
tests need `requests`, `biopython`, and live network.
