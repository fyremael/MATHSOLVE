"""Exact closed-return validation for the five legacy RH dispatches.

Historical jobs and intake bindings remain readable; no runtime execution
authority is granted. Missing or inconsistent evidence fails closed.
"""
import hashlib
import json
from pathlib import Path

RECORD = "contributions/RH-001/RH_LEGACY_QUEUE_CLOSEOUT_2026_12_04.json"
IDENTITIES = {
    1003: ("RH-R080-WP-A-IA-001", 6059225450),
    1004: ("RH-R080-WP-B-IA-001", 6076596820),
    1005: ("RH-R080-WP-C-IA-001", 6071609203),
    1006: ("RH-R057-WP-A-IA-001", 6076386887),
    1007: ("RH-R057-WP-B-IA-001", 6076443940),
}

def terminal_required(root: Path, job: dict) -> bool:
    return job.get("issue_number") in IDENTITIES and (root / RECORD).is_file()


def terminal_valid(root: Path, job: dict, dispatch: dict) -> bool:
    """Require both terminal status and exact historical intake custody."""
    try:
        i = job["issue_number"]
        did, cid = IDENTITIES[i]
        if (job["dispatch_id"] != did or dispatch["dispatch_id"] != did
                or dispatch["github_issue_number"] != i
                or dispatch["campaign"] != "RH-001"
                or dispatch["canonical_mutation_authorized"] is not False
                or dispatch["certification_authorized"] is not False
                or dispatch["protected_lease_required"] is not True
                or dispatch["dispatch_status"] != "CLOSED"
                or dispatch["lease_state"] != "RELEASED"
                or dispatch["terminal_record_path"] != RECORD):
            return False
        record = json.loads((root / RECORD).read_text())
        if (record["record_type"] != "RH_LEGACY_QUEUE_CLOSEOUT/1"
                or record["claim_effect"] != "NONE"
                or record["certification_effect"] is not False
                or record["independence_strength_adjudicated"] is not False
                or record["r080_synthesis"] != "contributions/RH-001/R080_QUEUE_001/RH-R080-COHORT-SYNTHESIS-001.md"
                or record["r057_review"] != "contributions/RH-001/R057_RECON_001/RH-R057-BOUNDED-ADJUDICATION-2026-12-04.md"
                or len(record["rows"]) != len(IDENTITIES)
                or {r["issue_number"] for r in record["rows"]} != set(IDENTITIES)):
            return False
        row = next(r for r in record["rows"] if r["issue_number"] == i)
        p = Path(job["dispatch_path"])
        tranche = "R080_QUEUE_001" if i <= 1005 else "R057_RECON_001"
        if p != Path("contributions/RH-001") / tranche / "dispatches" / (did + ".json"):
            return False
        prefix = p.parent.parent
        raw = prefix / "raw" / did / f"github-comment-{cid}.md"
        receipt = prefix / "receipts" / did / f"github-comment-{cid}.json"
        if (row["dispatch_id"] != did or row["result_comment_id"] != cid
                or row["dispatch_path"] != str(p)
                or row["raw_path"] != str(raw) or row["receipt_path"] != str(receipt)
                or row["cohort_id"] != job["cohort_id"]
                or row["task_commit"] != dispatch["task_commit"]
                or row["task_commit"] != job["task_commit"]):
            return False
        if any(f.is_absolute() or ".." in f.parts for f in (p, raw, receipt)):
            return False
        raw_hash = hashlib.sha256((root / raw).read_bytes()).hexdigest()
        receipt_bytes = (root / receipt).read_bytes()
        r = json.loads(receipt_bytes)
        return (raw_hash == row["raw_sha256"] == r["raw_sha256"]
                and hashlib.sha256(receipt_bytes).hexdigest() == row["receipt_sha256"]
                and r["dispatch_id"] == did and r["github_issue_number"] == i
                and r["github_comment_id"] == cid
                and r["task_commit"] == row["task_commit"]
                and r["task_sha256"] == row["task_sha256"]
                and r["raw_artifact_path"] == str(raw)
                and hashlib.sha256((root / dispatch["task_path"]).read_bytes()).hexdigest() == row["task_sha256"]
                and r["handling_state"] == "received_unadjudicated"
                and r["canonical_claim_effect"] is False
                and r["certification_effect"] is False
                and (root / record["r080_synthesis"]).is_file()
                and (root / record["r057_review"]).is_file())
    except (KeyError, TypeError, ValueError, OSError, StopIteration):
        return False
