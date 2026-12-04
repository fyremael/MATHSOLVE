from __future__ import annotations

import unittest
from unittest.mock import patch

import ci.ns_ci_github_contribution_intake as intake


class WorkerQueueIntakeBindingTest(unittest.TestCase):
    def event(self, actor: str = "alice"):
        return {
            "issue": {"number": 7, "title": "job", "body": "GCL-CONTRIBUTION-DISPATCH/1\n"},
            "comment": {
                "id": 99,
                "body": "ignored-by-mock",
                "created_at": "2026-10-05T01:00:00Z",
                "user": {"login": actor},
            },
        }

    def dispatch(self):
        return {
            "assignment_id": "A",
            "concurrency_mode": "independent_blind",
            "agent_ref": "AGENT",
        }

    def parsed(self):
        return {
            "preamble": {"dispatch_id": "NSCI-C2-A-BLIND-001", "assignment": "A"},
            "sections": {},
        }

    def run_validate(self, actor: str, reservation):
        comments = []
        with (
            patch.object(intake, "parse_result_comment", return_value=self.parsed()),
            patch.object(intake, "load_dispatch", return_value=(intake.NS_PROFILE, self.dispatch())),
            patch.object(intake, "validate_dispatch_issue", return_value=None),
            patch.object(intake, "queue_job_for_dispatch", return_value={"self_claimable": True, "collaboration_mode": "STAGED_DISCLOSURE", "visibility_phase": "BLIND_COLLECTION", "sibling_use_policy": "FORBIDDEN"}),
            patch.object(intake, "active_reservation", return_value=reservation),
        ):
            return intake.validate_event(self.event(actor), intake.ROOT, comments)

    def test_queue_result_requires_active_reservation(self):
        with self.assertRaisesRegex(intake.IntakeError, "no active worker reservation"):
            self.run_validate("alice", None)

    def test_queue_result_requires_reservation_owner(self):
        with self.assertRaisesRegex(intake.IntakeError, "does not match active worker reservation"):
            self.run_validate("bob", {"worker": "alice"})

    def test_queue_result_accepts_reservation_owner(self):
        _, _, _, observed = self.run_validate("alice", {"worker": "alice"})
        self.assertEqual(observed["worker_reservation"]["worker"], "alice")
        self.assertTrue(observed["queue_job"]["self_claimable"])


class LegacyRHTerminalTest(unittest.TestCase):
    def test_exact_closure_and_reactivation_negative_controls(self):
        import json
        from pathlib import Path
        from ci.gcl_rh_legacy_terminal import IDENTITIES, terminal_valid
        from ci.gcl_worker_queue import validate_dispatch, QueueError
        from ci.gcl_worker_queue_projection import projection
        root = Path(__file__).resolve().parents[1]
        jobs = json.loads((root / ".gcl/worker_queue/JOBS.json").read_text())["jobs"]
        seen = set()
        for job in jobs:
            i = job["issue_number"]
            if i not in IDENTITIES:
                continue
            seen.add(i)
            d = json.loads((root / job["dispatch_path"]).read_text())
            self.assertTrue(terminal_valid(root, job, d))
            self.assertFalse(terminal_valid(root, job, dict(d, lease_state="ACTIVE")))
            self.assertFalse(terminal_valid(root, job, dict(d, dispatch_status="READY_FOR_GITHUB_COMMENT")))
            self.assertFalse(terminal_valid(root, job, dict(d, certification_authorized=True)))
            self.assertFalse(terminal_valid(root, dict(job, issue_number=999999), d))
            with self.assertRaises(QueueError):
                validate_dispatch(job, {"number": i, "title": d["github_issue_title"]})
            out = projection("reconcile", issue_number=i, comments=[])
            self.assertEqual(out["reservation_state"], "CLOSED")
            self.assertIn(47953516, out["clear_field_ids"])
            self.assertIn(47953521, out["clear_field_ids"])
        self.assertEqual(seen, set(IDENTITIES))

    def test_tampered_raw_rejected(self):
        import json
        import tempfile
        import shutil
        from pathlib import Path
        from ci.gcl_rh_legacy_terminal import RECORD, terminal_valid
        root = Path(__file__).resolve().parents[1]
        jobs = json.loads((root / ".gcl/worker_queue/JOBS.json").read_text())["jobs"]
        job = next(j for j in jobs if j["issue_number"] == 1006)
        d = json.loads((root / job["dispatch_path"]).read_text())
        record = json.loads((root / RECORD).read_text())
        row = next(r for r in record["rows"] if r["issue_number"] == 1006)
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            for path in (RECORD, row["raw_path"], row["receipt_path"], d["task_path"],
                         record["r080_synthesis"], record["r057_review"]):
                dest = t / path
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(root / path, dest)
            self.assertTrue(terminal_valid(t, job, d))
            (t / row["raw_path"]).write_text("changed")
            self.assertFalse(terminal_valid(t, job, d))

if __name__ == "__main__":
    unittest.main()
