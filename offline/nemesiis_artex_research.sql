PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS sources (
 source_id INTEGER PRIMARY KEY AUTOINCREMENT, url TEXT NOT NULL UNIQUE,
 domain TEXT NOT NULL, title TEXT, published_date TEXT,
 retrieved_at_utc TEXT NOT NULL, robots_status TEXT NOT NULL,
 http_status INTEGER, sha256_raw TEXT, local_snapshot_path TEXT,
 independence_group TEXT NOT NULL,
 is_derived_summary INTEGER NOT NULL DEFAULT 0 CHECK (is_derived_summary IN (0,1)), notes TEXT);
CREATE TABLE IF NOT EXISTS repositories (
 repo_id INTEGER PRIMARY KEY AUTOINCREMENT, clone_name TEXT NOT NULL UNIQUE,
 origin_url TEXT, head_commit TEXT, release_tag TEXT,
 archive_status TEXT NOT NULL DEFAULT 'static_clone_only',
 working_tree_clean INTEGER NOT NULL DEFAULT 1 CHECK (working_tree_clean IN (0,1)), sha256_manifest TEXT, notes TEXT);
CREATE TABLE IF NOT EXISTS evidence_items (
 evidence_id INTEGER PRIMARY KEY AUTOINCREMENT,
 source_id INTEGER REFERENCES sources(source_id) ON DELETE SET NULL,
 repo_id INTEGER REFERENCES repositories(repo_id) ON DELETE SET NULL,
 evidence_plane TEXT NOT NULL CHECK (evidence_plane IN
  ('incident','code_capability','repository_history','operational_exposure','behavioral_pattern','attribution')),
 epistemic_label TEXT NOT NULL CHECK (epistemic_label IN
  ('observed','inferred','suspected','not_found')),
 category TEXT NOT NULL, technique_or_ref TEXT, summary TEXT NOT NULL,
 competing_explanation TEXT NOT NULL, severity_note TEXT, confidence_note TEXT,
 independence_group TEXT NOT NULL,
 verdict TEXT DEFAULT NULL CHECK (verdict IS NULL),
 created_at_utc TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS audit_events (
 event_id INTEGER PRIMARY KEY AUTOINCREMENT, event_type TEXT NOT NULL,
 target_ref TEXT NOT NULL, detail TEXT NOT NULL, sha256_after TEXT,
 logged_at_utc TEXT NOT NULL);
