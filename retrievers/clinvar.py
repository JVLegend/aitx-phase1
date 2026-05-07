"""ClinVar variant lookup via NCBI Entrez."""
import os
import time
from typing import Any

from Bio import Entrez

Entrez.email = os.environ.get("NCBI_EMAIL", "jvictordias@usp.br")
api_key = os.environ.get("NCBI_API_KEY")
if api_key:
    Entrez.api_key = api_key


def lookup_variant(genotype: list[dict]) -> list[dict]:
    """Return ClinVar evidence entries for each variant."""
    out = []
    now = int(time.time())
    for v in genotype:
        gene = v.get("gene", "")
        cdna = v.get("variant_cdna", "")
        if not gene or not cdna:
            continue
        term = f"{gene}[gene] AND {cdna}"
        try:
            with Entrez.esearch(db="clinvar", term=term, retmax=1) as h:
                rec = Entrez.read(h)
            ids = rec.get("IdList", [])
            if not ids:
                continue
            cv_id = ids[0]
            out.append({
                "source": f"https://www.ncbi.nlm.nih.gov/clinvar/variation/{cv_id}/",
                "time_accessed": now,
                "justification": f"ClinVar entry for {gene} {cdna}"
            })
        except Exception:
            continue
    return out
