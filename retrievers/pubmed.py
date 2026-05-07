"""PubMed retriever via Entrez esearch + esummary."""
import os
import time

from Bio import Entrez

Entrez.email = os.environ.get("NCBI_EMAIL", "jvictordias@usp.br")


def search_variant(genotype: list[dict], question_prompt: str = "", retmax: int = 5) -> list[dict]:
    out = []
    now = int(time.time())
    for v in genotype:
        gene = v.get("gene", "")
        cdna = v.get("variant_cdna", "")
        if not gene:
            continue
        term = f'{gene}[Title/Abstract] AND ({cdna} OR variant)' if cdna else f"{gene}[Title/Abstract]"
        try:
            with Entrez.esearch(db="pubmed", term=term, retmax=retmax) as h:
                rec = Entrez.read(h)
            for pmid in rec.get("IdList", []):
                out.append({
                    "source": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
                    "time_accessed": now,
                    "justification": f"PubMed result for {gene} {cdna}"
                })
        except Exception:
            continue
    return out
