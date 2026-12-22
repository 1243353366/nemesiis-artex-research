import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from tools import research_hygiene_audit as audit


class ResearchHygieneAuditTests(unittest.TestCase):
    def test_sources_reject_placeholders_short_hashes_and_duplicate_alternatives(self):
        entry = {
            "independence_group_id": "group-1",
            "evidence_grade": "A",
            "epistemic_bucket": "primary",
            "verdict": "demonstrated",
            "fetched_utc": "2026-01-01T00:00:00Z",
            "snapshot_sha256": "12345678",
            "alternatives_checked": ["ordinary behavior", "ORDINARY BEHAVIOR"],
            "drafted_by": "<author>",
            "verified_by": "reviewer",
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "sources.json").write_text(
                json.dumps({"entries": [entry]}), encoding="utf-8"
            )
            findings = []
            audit.validate_sources(
                root,
                findings,
                dt.datetime(2026, 1, 2, tzinfo=dt.timezone.utc),
                stale_days=90,
            )

        messages = [message for _, message in findings]
        self.assertTrue(any("placeholder" in message for message in messages))
        self.assertTrue(any("64-character SHA-256" in message for message in messages))
        self.assertTrue(any("two distinct alternatives" in message for message in messages))

    def test_sources_flags_stale_timezone_aware_snapshots(self):
        entry = {
            "independence_group_id": "group-1",
            "evidence_grade": "A",
            "epistemic_bucket": "primary",
            "verdict": "hypothesized",
            "fetched_utc": "2025-09-01T00:00:00Z",
            "snapshot_sha256": "a" * 64,
            "alternatives_checked": [],
            "drafted_by": "author",
            "verified_by": "reviewer",
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "sources.json").write_text(
                json.dumps({"entries": [entry]}), encoding="utf-8"
            )
            findings = []
            audit.validate_sources(
                root,
                findings,
                dt.datetime(2026, 1, 1, tzinfo=dt.timezone.utc),
                stale_days=90,
            )

        self.assertTrue(any("older than 90 days" in message for _, message in findings))

    def test_report_outputs_full_readme_digest_and_flags_truncated_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "tools").mkdir()
            (root / "fixtures").mkdir()
            (root / "offline").mkdir()
            (root / "tools" / "tool.py").write_text("", encoding="utf-8")
            (root / "fixtures" / "fixture.json").write_text("{}", encoding="utf-8")
            (root / "offline" / "snapshot.txt").write_text("", encoding="utf-8")
            (root / "README.md").write_text(
                "Example SHA-256: `5b72d8f3...`\n", encoding="utf-8"
            )
            (root / "PROVENANCE_SPEC.md").write_text(
                "\n".join(audit.REQUIRED_FIELDS), encoding="utf-8"
            )
            (root / "sources.json").write_text(
                '{"entries":[]}', encoding="utf-8"
            )
            (root / "LICENSE").write_text("License", encoding="utf-8")
            (root / "_config.yml").write_text("exclude:\n  - README_old.md\n", encoding="utf-8")
            report = audit.run_audit(root, check_external_links=False)

            expected_digest = audit.hashlib.sha256(
                (root / "README.md").read_bytes()
            ).hexdigest()

        self.assertIn(f"README.md SHA-256: `{expected_digest}`", report)
        self.assertIn("truncated 8-character hash", report)

    def test_link_parser_reports_malformed_urls_and_blocks_private_hosts(self):
        _, _, invalid = audit.markdown_links("[bad](http://[not-an-ip)")
        status, message = audit._request_url("http://127.0.0.1/")

        self.assertIn("http://[not-an-ip", invalid)
        self.assertIsNone(status)
        self.assertIn("public IP", message)


    def test_flow_exclude_and_null_verdict(self):
        self.assertTrue(audit.is_excluded("offline/x","exclude: [offline]\n"))

    def test_exact_error_count_positive_control(self):
        import tempfile,json
        entry={"independence_group_id":"g","evidence_grade":"B","epistemic_bucket":"primary","verdict":None,"fetched_utc":"2026-01-01T00:00:00Z","snapshot_sha256":"a"*64,"alternatives_checked":[],"drafted_by":"a","verified_by":"b"}
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/"sources.json").write_text(json.dumps({"entries":[entry]}),encoding="utf-8");f=[];audit.validate_sources(root,f,dt.datetime(2026,1,2,tzinfo=dt.timezone.utc),90);self.assertEqual(len(f),0)

    def test_demonstrated_rejects_de(self):
        for grade in ("D","E",None):
            entry={"independence_group_id":"g","evidence_grade":grade,"epistemic_bucket":"primary","verdict":"demonstrated","fetched_utc":"2026-01-01T00:00:00Z","snapshot_sha256":"a"*64,"alternatives_checked":["x","y"],"drafted_by":"a","verified_by":"b"}
            with tempfile.TemporaryDirectory() as d:
                root=Path(d);(root/"sources.json").write_text(json.dumps({"entries":[entry]}),encoding="utf-8");f=[];audit.validate_sources(root,f,dt.datetime(2026,1,2,tzinfo=dt.timezone.utc),90);self.assertTrue(any("A/B/C" in m for _,m in f))
    def test_null_verdict_ok(self):
        entry={"independence_group_id":"g","evidence_grade":"B","epistemic_bucket":"primary","verdict":None,"fetched_utc":"2026-01-01T00:00:00Z","snapshot_sha256":"a"*64,"alternatives_checked":[],"drafted_by":"a","verified_by":"b"}
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/"sources.json").write_text(json.dumps({"entries":[entry]}),encoding="utf-8");f=[];audit.validate_sources(root,f,dt.datetime(2026,1,2,tzinfo=dt.timezone.utc),90);self.assertEqual(f,[])

if __name__ == "__main__":
    unittest.main()
