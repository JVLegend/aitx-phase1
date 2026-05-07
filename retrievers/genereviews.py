"""GeneReviews retriever — searches Bookshelf for gene-specific chapters."""
import os
import time

from Bio import Entrez

Entrez.email = os.environ.get("NCBI_EMAIL", "jvictordias@usp.br")


def fetch(genotype: list[dict]) -> list[dict]:
    out = []
    now = int(time.time())
    for v in genotype:
        gene = v.get("gene", "")
        if not gene:
            continue
        term = f"{gene}[All Fields] AND genereviews[Filter]"
        try:
            with Entrez.esearch(db="books", term=term, retmax=1) as h:
                rec = Entrez.read(h)
            ids = rec.get("IdList", [])
            if not ids:
                continue
            book_id = ids[0]
            out.append({
                "source": f"https://www.ncbi.nlm.nih.gov/books/NBK{book_id}/",
                "time_accessed": now,
                "justification": f"GeneReviews chapter on {gene}"
            })
        except Exception:
            continue
    return out
