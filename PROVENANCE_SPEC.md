# Provenance Spec
## Required sources.json fields
- `independence_group_id`: non-empty origin or independence identifier
- `evidence_grade`: provenance grade assigned to the source
- `epistemic_bucket`: evidence classification
- `verdict`: one of `null`, `hypothesized`, `demonstrated`, `disputed`, or `retracted`
- `fetched_utc`: timezone-aware ISO 8601 fetch timestamp
- `snapshot_sha256`: full 64-character SHA-256 digest of the archived snapshot
- `alternatives_checked`: array of distinct competing explanations or alternatives
- `drafted_by`: non-empty human or service handle responsible for the draft
- `verified_by`: non-empty human or service handle responsible for verification

independence_group_id: one primary origin counts once. Forks ig_artex_upstream_codebase; staging logs ig_nemesiis_staging_log_cluster; Microsoft ig_microsoft_defender_telemetry; media echoes inherit origin. Split only distinct raw collection documented.
Verdict states null/hypothesized/demonstrated/disputed/retracted with signer UTC, drafted_by vs verified_by.
Demonstrated requires Grade A/B/C primary full SHA256/commit, >=2 alternatives, wild impact >=2 independence groups unless authoritative own breach/patch.
MVP thresholds FP=0 negative controls, acceptance positive controls not quarantined. No execution untrusted code/access third-party attacker infra.

Illustrative schema example only: pasted JSON example is not a live entry.
Live sources.json entries only after sha256sum archived snapshot, real fetched_utc, real handle. No angle-bracket placeholders in live sources.json.
