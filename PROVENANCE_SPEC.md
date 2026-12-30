# Provenance Spec
independence_group_id: one primary origin counts once. Forks ig_artex_upstream_codebase; staging logs ig_nemesiis_staging_log_cluster; Microsoft ig_microsoft_defender_telemetry; media echoes inherit origin. Split only distinct raw collection documented.
Verdict states null/hypothesized/demonstrated/disputed/retracted with signer UTC, drafted_by vs verified_by.
Demonstrated requires Grade A/B/C primary full SHA256/commit, >=2 alternatives, wild impact >=2 independence groups unless authoritative own breach/patch.
MVP thresholds FP=0 negative controls, acceptance positive controls not quarantined. No execution untrusted code/access third-party attacker infra.

Illustrative only, not live.
Live sources.json entries only after sha256sum archived snapshot, real fetched_utc, real handle. No angle-bracket placeholders in live sources.json.

## Required entry fields
- `evidence_grade`: A/B/C/D/E per grading rules; demonstrated requires A/B/C primary.
- `epistemic_bucket`: primary, secondary, or hypothesized plane of the claim.
- `verdict`: null, hypothesized, demonstrated, disputed, or retracted.
- `snapshot_sha256`: full 64-hex SHA-256 of the archived snapshot.
- `alternatives_checked`: competing explanations checked; demonstrated requires at least two.

- `independence_group_id`
- `fetched_utc`
- `drafted_by`
- `verified_by`

Decision Receipt: Action / Evidence / Reason / Confidence-Override; fields include override_by and lock_expires_utc (UTC, null when no override/lock).
