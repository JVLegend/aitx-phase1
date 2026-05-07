"""ClinicalTrials.gov v2 API retriever.

Docs: https://clinicaltrials.gov/data-api/api
"""
import time
import requests
from typing import Any

BASE = "https://clinicaltrials.gov/api/v2/studies"


def search(genotype: list[dict], clinical_context: str = "", status: str = "RECRUITING") -> list[dict]:
    """Search for active trials matching the gene/condition."""
    if not genotype:
        return []
    gene = genotype[0].get("gene", "")
    if not gene:
        return []

    params = {
        "query.term": gene,
        "filter.overallStatus": status,
        "pageSize": 10,
        "format": "json",
    }
    try:
        r = requests.get(BASE, params=params, timeout=15)
        r.raise_for_status()
        data = r.json()
    except Exception:
        return []

    studies = data.get("studies", [])
    out = []
    now = int(time.time())
    for s in studies[:5]:
        nct = s.get("protocolSection", {}).get("identificationModule", {}).get("nctId", "")
        title = s.get("protocolSection", {}).get("identificationModule", {}).get("briefTitle", "")
        if not nct:
            continue
        out.append({
            "source": f"https://clinicaltrials.gov/study/{nct}",
            "time_accessed": now,
            "justification": f"Active trial: {title}"
        })
    return out
