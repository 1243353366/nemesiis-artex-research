<div class="revan-sabers" aria-hidden="true"><i class="violet"></i><i class="crimson"></i></div>

**LEGAL DISCLAIMER: Research that is legal where I am may be illegal in your jurisdiction. Europe and other U.S. states can have stricter laws than Michigan. This is defensive research documentation, not legal advice and not authorization to access, probe, download from, or interfere with any system you do not own or have explicit written permission to test. Check your local law first.**


# NemesIIS / ARTEX Defensive Research

Author: Aadi Shankar
Date: 2026-12-19

<nav class="main-nav" aria-label="Research pages"><a href="./">Research</a><a href="gallery.html">Image gallery</a><a href="AI_ON_AI_DEFENSE.html">AI-on-AI defense</a><a href="shadow-graph.html">Shadow graph</a></nav>

<nav class="main-nav" aria-label="Jump to section"><a href="eli5.html">Jump: Explain like I am five</a><a href="gallery.html"><img class="link-icon" src="assets/icon-gallery.svg" alt="">Gallery</a><a href="mantis.html"><img class="link-icon" src="assets/icon-mantis.svg" alt="">Mantis</a><a href="research.html"><img class="link-icon" src="assets/icon-research.svg" alt="">Research</a><a href="#contents">Jump: Contents</a><a href="#verified-incident-core">Jump: Incident core</a><a href="#corrections">Jump: Corrections</a><a href="#defensive-keepers">Jump: Keepers</a><a href="#evidence-quality-audit-integration">Jump: Supporting evidence</a><a href="#provenance-manifest">Jump: Provenance</a><a href="#method-boundary-what-was-and-was-not-done">Jump: Limitations</a><a href="#corrections">Jump: Competing explanations</a></nav>

<div class="image-grid">
<img src="assets/evidence-planes.svg" alt="Diagram of evidence planes: primary, secondary, and hypothesized">
<img src="assets/verdict-null.svg" alt="Diagram stating verdict null when evidence is insufficient">
</div>


---

## Contents

<details><summary>Contents categories: incident, evidence, provenance, dated updates (105 entries)</summary>
- [Contents](#contents)
- [NemesIIS / ARTEX — defensive research report](#nemesiis--artex--defensive-research-report)
- [Verified incident core](#verified-incident-core)
- [Corrections](#corrections)
- [Code findings (static, file:line in full agent reports)](#code-findings-static-fileline-in-full-agent-reports)
- [AI quirks measured](#ai-quirks-measured)
- [Defensive keepers](#defensive-keepers)
- [Architecture conclusion](#architecture-conclusion)
- [Code quirks, breadcrumbs, artifacts, tool stylometry](#code-quirks-breadcrumbs-artifacts-tool-stylometry)
- [Manual VirusTotal submission package (human sends; ethics boundary)](#manual-virustotal-submission-package-human-sends-ethics-boundary)
- [AI-coding taxonomy applied to ARTEX collective diff](#ai-coding-taxonomy-applied-to-artex-collective-diff)
- [Threat-identification taxonomy applied](#threat-identification-taxonomy-applied)
- [Static-analysis safety boundary](#static-analysis-safety-boundary)
- [Hard constraints and independence model](#hard-constraints-and-independence-model)
- [Verification notes and clarifications (2026-12-19)](#verification-notes-and-clarifications-2026-12-19)
- [Provenance Manifest](#provenance-manifest)
- [Method boundary (what was and was not done)](#method-boundary-what-was-and-was-not-done)
- [Report integrity](#report-integrity)
- [Cloned public repositories examined (all working trees clean, unmodified)](#cloned-public-repositories-examined-all-working-trees-clean-unmodified)
- [Open human decisions (not taken by the agent)](#open-human-decisions-not-taken-by-the-agent)
- [Additional primary sources (added 2026-12-19)](#additional-primary-sources-added-2026-12-19)
- [Operating instructions adopted for this research](#operating-instructions-adopted-for-this-research)
- [Niche/technical sources verification (2026-12-19)](#nichetechnical-sources-verification-2026-12-19)
- [Offline research store](#offline-research-store)
- [Static pattern-match vulnerability scan (all 11 repos)](#static-pattern-match-vulnerability-scan-all-11-repos)
- [Summed attack picture and self-exposure irony](#summed-attack-picture-and-self-exposure-irony)
- [Frozen fixture schema deliverable (before correlator)](#frozen-fixture-schema-deliverable-before-correlator)
- [Adversarial review: fixture validator vs its own 12 rules (2026-12-19)](#adversarial-review-fixture-validator-vs-its-own-12-rules-2026-12-19)
- [Encrypted-child listener scan against ARTEX corpus (2026-12-16)](#encrypted-child-listener-scan-against-artex-corpus-2026-12-16)
- [December 16 update: corrections are outdated information, not failure](#december-16-update-corrections-are-outdated-information-not-failure)
- [Saved source links supplied December 16 (reported-only until opened)](#saved-source-links-supplied-december-16-reported-only-until-opened)
- [December 17 update](#december-17-update)
- [December 16–17 verification update](#december-1617-verification-update)
- [Master compendium defensive integration (Dec 17)](#master-compendium-defensive-integration-dec-17)
- [Confidence-label and citation audit](#confidence-label-and-citation-audit)
- [Evidence-quality audit integration](#evidence-quality-audit-integration)
- [Social-engineering weaknesses applied to ARTEX (Dec 18)](#social-engineering-weaknesses-applied-to-artex-dec-18)
- [Cloud-layer weaknesses and lawful provider escalation](#cloud-layer-weaknesses-and-lawful-provider-escalation)
- [Dec 19 source sweep](#dec-19-source-sweep)
- [Cross-source validation Dec 19](#cross-source-validation-dec-19)
- [Scope honesty: the one that slipped](#scope-honesty-the-one-that-slipped)
- [Unconventional sources Dec 19](#unconventional-sources-dec-19)
- [Auto-crawler additions (corroborated, reported-only)](#auto-crawler-additions-corroborated-reported-only)
- [Crawler citogenesis guards](#crawler-citogenesis-guards)
- [Crawler tie-breaker 3-state](#crawler-tie-breaker-3-state)
- [Unconventional source buckets](#unconventional-source-buckets)
- [Dark-web passive feed check Dec 19](#dark-web-passive-feed-check-dec-19)
- [Passive leak check methodology Dec 19](#passive-leak-check-methodology-dec-19)
- [Government primary-source tier](#government-primary-source-tier)
- [Official open-source workbench references](#official-open-source-workbench-references)
- [Dorking legality boundary](#dorking-legality-boundary)
- [Dec 15-19 delta supplied](#dec-15-19-delta-supplied)
- [Adversarial audit fixes Dec 19](#adversarial-audit-fixes-dec-19)
- [Passive OSINT redundancy tools](#passive-osint-redundancy-tools)
- [v1.0 freeze note](#v10-freeze-note)
- [Own-device shadow graph](#own-device-shadow-graph)
- [VoIP measurement](#voip-measurement)
- [Incorporated shadow ecosystem](#incorporated-shadow-ecosystem)
- [Dual crawler Dec 20 (3-state referee)](#dual-crawler-dec-20-3-state-referee)
- [Phone-ARTEX connection](#phone-artex-connection)
- [Crawler blind-spot complements](#crawler-blind-spot-complements)
- [Unfakeable traces code/phone](#unfakeable-traces-codephone)
- [Distributed crawler direction](#distributed-crawler-direction)
- [Dual crawler Dec 21 (3-state referee)](#dual-crawler-dec-21-3-state-referee)
- [Dec 21 dense update (dated planes, not Dec 21-new unless stated)](#dec-21-dense-update-dated-planes-not-dec-21-new-unless-stated)
- [Fourth wall](#fourth-wall)
- [CRN 2026 AI attacks patterns](#crn-2026-ai-attacks-patterns)
- [TrojanPony patterns](#trojanpony-patterns)
- [Tracebit canaries patterns](#tracebit-canaries-patterns)
- [Code review findings Dec21](#code-review-findings-dec21)
- [Code review fixes Dec21](#code-review-fixes-dec21)
- [Pass 3 prune drift](#pass-3-prune-drift)
- [Own-perimeter tarpit](#own-perimeter-tarpit)
- [Disk-level tarpit bounds](#disk-level-tarpit-bounds)
- [VPS honeypot deployment](#vps-honeypot-deployment)
- [Honeypot tarpit spec](#honeypot-tarpit-spec)
- [Passive infrastructure clustering](#passive-infrastructure-clustering)
- [VPS backup/control plane](#vps-backupcontrol-plane)
- [Dual crawler Dec 22 (3-state referee)](#dual-crawler-dec-22-3-state-referee)
- [Dual crawler Dec 23 (3-state referee)](#dual-crawler-dec-23-3-state-referee)
- [Dual crawler Dec 24 (3-state referee)](#dual-crawler-dec-24-3-state-referee)
- [Dual crawler Dec 25 (3-state referee)](#dual-crawler-dec-25-3-state-referee)
- [Gov primary crawler Dec 25 (3-state referee)](#gov-primary-crawler-dec-25-3-state-referee)
- [Dec 25 addendum: cost, scale, counterweights (verdict null)](#dec-25-addendum-cost-scale-counterweights-verdict-null)
- [Token compulsion: why deception works differently on agents (verdict null)](#token-compulsion-why-deception-works-differently-on-agents-verdict-null)
- [Substrate is the memory: in-memory compute meets ARTEX (verdict null)](#substrate-is-the-memory-in-memory-compute-meets-artex-verdict-null)
- [Clean-room Mantis-style simulation (Dec 25, verdict null)](#clean-room-mantis-style-simulation-dec-25-verdict-null)
- [AI-on-AI defense briefing](#ai-on-ai-defense-briefing)
- [Dual crawler Dec 25 PM (3-state referee)](#dual-crawler-dec-25-pm-3-state-referee)
- [Dual crawler Dec 26 (3-state referee)](#dual-crawler-dec-26-3-state-referee)
- [Orlando Health Dec 26 (victim primary, verdict null)](#orlando-health-dec-26-victim-primary-verdict-null)
- [Dark-web passive check Dec 26 (Grade D/E leads)](#dark-web-passive-check-dec-26-grade-de-leads)
- [ARTEX research crawler Dec 26 (Rust+Python, bounded)](#artex-research-crawler-dec-26-rustpython-bounded)
- [Telegram/WhatsApp surface Dec 26 (passive, Grade D/E)](#telegramwhatsapp-surface-dec-26-passive-grade-de)
- [TechTarget/TrendAI Dec 22 (secondary)](#techtargettrendai-dec-22-secondary)
- [Pages sync crawler Dec 26](#pages-sync-crawler-dec-26)
- [Dual crawler Dec 26 PM (3-state referee, verdict null)](#dual-crawler-dec-26-pm-3-state-referee-verdict-null)
- [Audit fixes Dec 26](#audit-fixes-dec-26)
- [Dual crawler Dec 26 evening (3-state referee, verdict null)](#dual-crawler-dec-26-evening-3-state-referee-verdict-null)
- [Dual crawler Dec 27](#dual-crawler-dec-27-3-state-referee-verdict-null)
- [Dual crawler Dec 28](#dual-crawler-dec-28-3-state-referee-verdict-null)
- [Dual crawler Dec 29](#dual-crawler-dec-29-3-state-referee-verdict-null)
- [Dual crawler Dec 30](#dual-crawler-dec-30-3-state-referee-verdict-null)
- [Dual crawler Dec 31](#dual-crawler-dec-31-3-state-referee-verdict-null)
- [Dual crawler Jan 1](#dual-crawler-jan-1-3-state-referee-verdict-null)
- [Mirror](#mirror)
</details>

## NemesIIS / ARTEX — defensive research report

Static only. Nothing run, no staging/victim infrastructure accessed. Research published here at the author's direction; Python tools and honeypot-tarpit app included.
Date: 2026-12-19.

## Verified incident core

[Back to Contents](#contents) · [Jump: Supporting evidence](#evidence-quality-audit-integration) · [Jump: Provenance](#provenance-manifest) · [Jump: Limitations](#method-boundary-what-was-and-was-not-done) · [Jump: Competing explanations](#corrections)
- CVE-2026-142748 NemesIIS: critical pre-auth RCE, ASP.NET/.NET Framework on IIS. Microsoft patch 2026-12-08; CISA KEV 2026-12-09, ransomware use Known; Unit 42 CVSS 9.8.
- Microsoft directly observed ARTEX in many NemesIIS attacks: w3wp.exe -> vbc.exe, command probe containing artex intent marker, machineKey/config searches.
- FBI IC3 I-120526-PSA (2026-12-05) and Nov 13 ARTEX FLASH real; advisory predates NemesIIS campaign, establishes prior tradecraft only.
- Infrawatch: actor records showed 123 working webshells on 81 US government servers, 65 entities, 31 full system-level control; task counter +928 in 12h45m. Counter advance != 928 successful autonomous intrusions.
- SOCRadar later snapshot differs by counting rules: 92 hosts/78 orgs shells, 96 orgs code execution, 38 SYSTEM hosts.
- Hudson Rock stricter retained-identity subset: 57 identity responses, 44 hostnames, 15 SYSTEM responses/14 hostnames. Different threshold, not contradiction.

## Corrections

[Back to Contents](#contents) · [Jump: Supporting evidence](#evidence-quality-audit-integration) · [Jump: Provenance](#provenance-manifest) · [Jump: Limitations](#method-boundary-what-was-and-was-not-done) · [Jump: Competing explanations](#corrections)
- "~80 agencies" conflates units. Defensible: 81 servers / 65 entities (Infrawatch).
- NASA/DOE naming reported-only via Reuters secondary reporting; Patent Office limited breach stronger.
- 500+ hosts is a second separate operator (527 hosts/273 org associations, Hudson Rock), not the government campaign.
- Chinese-language notes supported; nationality/state alignment/sponsorship not established. SOCRadar/Hudson Rock explicitly warn language is not attribution.
- nemesis_hits.tsv / nemesis_shells.tsv / deliver.log: not in primary reports reviewed, zero hits in all cloned ARTEX code. Operator artifacts if real, not framework defaults.
- Vulnerability discovery was coordinated Searchlight/OpenAI + Microsoft; campaign reconstruction depended on exposed staging. Keep separate.
- Ransomware clusters verified generally (Unit 42); not established as same operator.

## Code findings (static, file:line in full agent reports)
- Auth fail-open CONFIRMED old code: Core-RCE server/auth.go:128-160 discards DB read error, SetSetting upsert overwrites admin hash, route auth-exempt; unbounded pgx pool db/db.go:132. Fixed Hinln-lineage: error->503, InsertSettingIfAbsent, pool cap 32. BaaRai: one-time setup token, 12-char min. Exact v0.3.14 PARTIAL: richard1230 clone is README only, source is release tarball not inspected.
- Console bind 8787/8788 all interfaces older forks CONFIRMED; BaaRai localhost default. 8080 console NOT FOUND.
- Token in URL query CONFIRMED older (auth.go extractToken, api.ts SSE), removed BaaRai.
- Guardrails stripped CONTRADICTED: .gov/.gov.cn/.edu/.edu.cn fuzzy blocks present every fork, user-disableable; .mil NOT FOUND; approval intercept native; AegisHook only UI credit.
- Fingerprints PARTIAL: artex-enrich/1.0, spa-api-recon UA, ARTEX-Assessment/1.0 deliberate; X-* correlation NOT FOUND core; /tmp NOT FOUND Core; quotaAwareTransport confirmed provider-side; norma SDK confirmed lineage.
- search_all_worker_traces / exploration_anchors CONFIRMED BaaRai.
- Docker socket PARTIAL improving: none Core/Hinln, read-only proxy RuoJi6, runner-only BaaRai. No .env/pem/jwt.key in clones; secret shapes in tests/fixtures only, redacted.
- Comment language mixing CONFIRMED fork-dependent; BaaRai/scopeweaver translated.

## AI quirks measured
Pedagogical comments, verbose naming, defensive coding, placeholders, unicode: present but PARTIAL and comparable/higher in human detection corpus. Echo banners, canonical flags, markdown scratchpads: NOT FOUND distinctive. Zero-width: 0. Timing/cadence/zero-typos UNTESTED from repos. Quirks are pattern evidence, never authorship proof; fork corpus is one lineage counted repeatedly.

## Defensive keepers
ThreatDefence/agentic-attack-detections (MIT, caveat generated duplication + incident-derived indicators) and offseq/nemesiis-check (MIT, no exploit-shaped requests). zglozman triggers code execution, unlicensed; 0xSebin working exploit, unlicensed, offensive only.

## Architecture conclusion
Most F01-F35 already exists across Causation/Lacuna/Cage/Strata/forge. Genuinely new: telemetry ingestion/normalization, expected-event engine over streams, evidence-fusion correlator with independence weighting, cadence detector, adversary-side source class with corroboration, response verification.
MVP: offline synthetic IIS/Sysmon/DNS/container fixtures, expectations registry, absence/delta/cadence/egress detectors, evidence graph, epistemology labels, verdict null, hash chain + external anchor, mandatory competing explanations, synthetic FP/FN evaluation.
Out permanently: exploit execution, attacker infrastructure access, retaliation, attribution from IP/language/behavior, AI-authorship score, investigated agent as sole evidence source.

Sources are cited inline; reported-only material stays labelled.

## Code quirks, breadcrumbs, artifacts, tool stylometry

### Code quirks
- Fail-open auth in old lineage: DB read error discarded, empty existing password treated as uninitialized, upsert overwrites admin hash. Happy path works; error path becomes authority.
- First-come admin claim: older console bound all interfaces on 8787/8788.
- Token in URL query for SSE in older forks; later removed.
- Tool-surface churn: search_all_worker_traces and exploration_anchors added, accidentally unbound, re-bound, narrowed across versions.
- Intent vocabulary: sequential numbered intents, framework/intent markers leaking into commands; Microsoft observed this in exploitation.
- Provider-side fingerprint: quotaAwareTransport, norma SDK lineage, model-provider retry/session handling.
- Guardrail shape: .gov/.edu fuzzy blocks seeded but user-disableable; approval intercept native. Friction, not hard boundary.
- Fork divergence: BaaRai hardened/translated, ScopeWeaver expanded guardrails, older forks retained exposure defaults.

### Breadcrumbs
- No .env, private keys, JWT keys, or live credentials in clones; secret shapes in tests/fixtures/mock data only, redacted.
- TODO/FIXME density 117-444 hits in ARTEX forks: ordinary development residue.
- Comment language mixing is a lineage marker: Core/Hinln/RuoJi6/RC-CHN mix Chinese/English; BaaRai/ScopeWeaver translated.
- Default identifiers: artex-enrich/1.0, spa-api-recon, deliberate ARTEX-Assessment/1.0.
- Paste incident filenames absent from code: operator artifacts, not framework defaults.

### Artifacts
- Changelogs narrate failure modes (pool exhaustion, token leakage) — self-documenting breadcrumbs.
- RuoJi6 HTTP_USER_AGENT.md documents ARTEX-worker/1.0 as mock-only, never emitted; prevents false fingerprint claim.
- Detection repos label incident-derived indicators as reporting, not code-derived.
- Fork hash diffs show divergent continuations, not mirrors.

### Stylometry of the tool
ARTEX reads as accretion around an LLM loop: verbose schemas, rigid task/intent language, trace-searching its own prior work, anchoring exploration nodes to assets, defensive structure in some places and fail-open authority in others. Signature is machine-paced task decomposition + self-referential trace management + uneven boundary discipline, not polite comments.
Generic quirks measured weak: pedagogical comments, textbook naming, placeholders, Unicode, defensive coding at similar/higher rates in human detection code. Echo banners, Markdown scratchpads, canonical flags not distinctive. Zero-width absent.
Defensible fingerprint: sequential intents, rapid request mutation, trace self-query, provider transport patterns, old console exposure defaults, fork guardrail posture. Pattern evidence only, never authorship proof or attribution.

## Manual VirusTotal submission package (human sends; ethics boundary)

Prepared for manual submission by Aadi. Aadi did not send anything to VirusTotal.
Reason: no malware sample, webshell, credential file, or victim data was collected;
exposed staging was not accessed. A human should decide what enters a public
threat-intelligence system, because URL/file submissions can become visible to
the security community and may affect third parties.

Important: VirusTotal / Google Threat Intelligence aggregates vendor verdicts and
produces no verdict of its own; it cannot modify vendor detections. Manual
submission therefore means (a) submitting public URLs for scanning, and/or
(b) adding a factual comment/context, and/or (c) contacting a specific vendor
analyst if a detection is wrong or missing. It is not a takedown request.

### URLs a human may choose to submit for URL scanning
- https://github.com/0xSebin/NemesIIS-PowerShell  (working exploit, unlicensed)
- https://github.com/zglozman/nemesiis-check  (triggers code execution, unlicensed)
- ARTEX continuation forks, if the human judges public scanning appropriate:
  https://github.com/BaaRai/ARTEX
  https://github.com/RuoJi6/ARTEX
  https://github.com/RC-CHN/ARTEX
  https://github.com/Core-RCE/ARTEX-original-version
Do NOT submit: exposed staging URLs, webshell URLs, victim hostnames, credentials,
machineKeys, target lists, or any non-public indicator from incident reporting.
None are included in this document.

### VirusTotal comment (copy/paste, edit before sending)
Defensive research context, 2026-12-19. CVE-2026-142748 (NemesIIS) is a critical
pre-auth ASP.NET/IIS RCE patched 2026-12-08 and listed in CISA KEV 2026-12-09.
Microsoft directly observed the ARTEX agentic framework in NemesIIS exploitation.
Static review only; nothing was executed and no attacker infrastructure was accessed.
Older ARTEX lineage contained an auth fail-open (DB error discarded, admin hash
upsert overwrite), all-interface console bind, and query-string session tokens;
later forks fixed these. Guardrail blocks for .gov/.edu were present and
user-disableable. This comment is context for analysts, not an attribution claim:
language/task markers are pattern evidence only. Sources: Microsoft Security Blog
2026-12-11, CISA alert 2026-12-10, FBI IC3 I-120526-PSA, Infrawatch, SOCRadar,
Hudson Rock, Unit 42.

### Human checklist before sending
1. Confirm each URL is public and intended for community scanning.
2. Remove anything that could identify victims or expose credentials.
3. State static-only method and uncertainty; do not claim attribution.
4. If asking a vendor to change a verdict, contact that vendor directly with the
   VirusTotal report link; VirusTotal cannot override vendor detections.
5. Keep a copy of what was sent, when, and to whom.

## AI-coding taxonomy applied to ARTEX collective diff

Static scan, 11 clones, no code executed. ARTEX forks 6,454 files/~1.65M lines,
~5,134 unique hashes; roughly one-fifth lineage duplication. Counts are pattern
hits, not authorship evidence.

1. Harmless PARTIAL: documentation mass confirmed (READMEs 432-1,326 lines),
TODO/FIXME 23-163/fork, pedagogical comments not distinctive (2-16/fork),
naming drift mostly translation state, defensive coding normal engineering.
2. Harmful CONFIRMED code/security, PARTIAL git: auth fail-open Core-RCE
server/auth.go:133, fixed Hinln InsertSettingIfAbsent; all-interface console
older forks, BaaRai localhost; token-in-query removed BaaRai; docker socket
posture improves by fork. No live hardcoded credentials found. Provenance
ambiguity confirmed: v0.3.14 tarball-only. False test confidence UNTESTED.
3. Weird CONFIRMED breadcrumbs/contradictions, PARTIAL feedback loops:
prompt remnants 17-91/fork, debug prints 81-425, zero-width absent in ARTEX,
guardrails seeded yet disableable, .mil absent, AegisHook UI credit only.
Recursive self-improvement doc + trace self-query = self-confirmation risk by
design; false validation UNTESTED statically.
4. Capability vs permission CONFIRMED central: autonomous editing/terminal/
browser/delegation/memory by design; permission layer exists but lagged
capability historically.
5. Funny only evidenced: README-is-the-product PARTIAL, Schroedinger tool
CONFIRMED once (trace tools unbound, CHANGELOG:947), accidental framework
PARTIAL (444 -> 1,942 files), infinite TODO NOT FOUND.
6. Provenance PARTIAL weakest: lineage by hash diff yes, per-change authorship
no. No session logs, prompts, signed manifests. Changelog self-reported.
7. Artifacts: diffs/lockfiles/CI/fixtures/changelogs present; SBOM, signed
attestations, agent logs, coverage trends, provenance manifests absent.
ThreatDefence generated duplication = artifact accumulation confirmed.
8. Six-layer gaps: input and integrity weakest; change/reconstruction strongest
available; verification independence unproven.
9. Priority detections: critical auth/security defaults confirmed historically,
live secrets not found; high fork divergence and tool unbinding confirmed,
tests+implementation same-change UNTESTED shallow history; medium doc
divergence, duplicate implementations, unused artifacts confirmed.
10. Corpus top ten: security regression, provenance loss, capability-permission
lag, self-validation risk, silent behavior modification, fork divergence,
documentation divergence, artifact accumulation, dependency surface,
verification-theater risk.

Bottom line: code problems real and largely fixed later; process problems
(capability before permission) shaped exposure; evidence problems remain.

## Threat-identification taxonomy applied

Static mapping; incident-observed vs corpus-capability kept separate; attribution
unknown unless sourced. Labels observed/inferred/suspected/not_found.

1 Recon OBSERVED: 4,944 hosts fingerprinted, >12,000 target list, 1,386+ military
targeted unsuccessfully. T1595. Corpus recon tooling; .gov/.edu blocks disableable.
2 Initial access OBSERVED: CVE-2026-142748, T1190. Phishing/credential stuffing not found.
3 Execution OBSERVED: w3wp->vbc, intent marker, PowerShell/certutil some clusters. T1059.
4 Persistence OBSERVED webshell T1505.003; machineKey ViewState risk inferred T1552;
registry/task/service persistence not found.
5 Privilege escalation outcome OBSERVED (31-38 SYSTEM depending snapshot/threshold),
mechanism partly inferred; PrintSpoofer/GodPotato attempts partly blocked.
6 Defense evasion SUSPECTED: UA spoofing tradecraft T1036 inferred; log tampering
not found; exposed staging is anti-forensics failure.
7 Credential access OBSERVED search: machineKey/config/connection strings T1552.001.
T1003 not tagged without memory-access telemetry.
8 Discovery OBSERVED: IPC/NETLOGON/SYSVOL, config/database search T1083; agent trace
self-query distinctive corpus artifact.
9 Lateral movement SUSPECTED only; T1021 not tagged observed.
10 C2 exposure OBSERVED, HTTP/S control inferred T1071.001; beaconing/DNS/DGA not found.
Console exposure code-side; quotaAwareTransport is provider transport, not C2.
11 Collection/exfiltration SUSPECTED; bulk theft not established; T1041/T1567 not tagged.
12 Impact OBSERVED separate clusters: ransomware T1486, mining T1496; same-actor link
to government operator not established. Wiper/DDoS/denial-of-wallet not found.
13 Terminology: webshell backdoor, loader second operator; ARTEX framework not family.
14 AI-specific OBSERVED/INFERRED: Microsoft observed ARTEX generally; government
campaign confidence split Infrawatch high, SOCRadar low-moderate, Hudson Rock
non-committal. ATLAS IDs not assigned unverified; local tag ai:agentic-exploitation.
15 Scanner: hierarchical tags + opsec_exposure.* + provenance.*, label and evidence
plane on every tag, never flat malicious/benign.
16 Evidence fields: technique_id/url, category, label, evidence_plane, observed_event,
source_artifact, timestamp+skew, process ancestry, user_context, asset_id,
network_indicator (no credentials/shell URLs), severity separate from confidence,
alternative_explanations ordinary-first, attribution state, independence_group,
evidence_integrity hash+external anchor, verdict null.
17 References: ATT&CK behavior, D3FEND defense, ATLAS AI (verify IDs), Sigma/YARA
detection, CWE/CAPEC weakness/pattern, KEV/NVD vulnerability state, SLSA/in-toto/
Sigstore provenance. Canonical URLs in reference registry; STIX source of truth.

Bottom line: successful access, incompetent OPSEC. Exploitation, webshell
persistence, credential hunting, SYSTEM outcome observed; lateral movement, bulk
exfiltration, deliberate anti-forensics, destructive impact not established for
government operator.

## Static-analysis safety boundary

Static analysis has its own attack surface: parsers, archive handlers, document
processors, image/PDF renderers, and malware-scanning libraries can contain
vulnerabilities triggered by malicious input. Handling rules for this research:
- No execution of ARTEX, exploit, checker, payload, or sample code.
- No archive extraction of untrusted tarballs; richard1230 v0.3.14 tarball was
  not downloaded or extracted.
- Text-only scanning with file-size caps; binary/document parsing avoided.
- No access to exposed staging, webshells, victim systems, or operator infra.
- Secrets redacted by type/location/hash; no credential testing.
- Future work: isolated/sandboxed environment, resource limits, updated parsers,
  network egress denied by default, disposable workspace, hash-before-open,
  human approval before any submission or external contact.
Rationale recorded at Aadi's direction, 2026-12-14: curiosity without a brake
needs the brake built into the process, and defensive intent documented before
anyone has to ask why this research exists.

## Hard constraints and independence model

Evidence planes preserved separately: incident, code capability, repository
history, operational exposure, behavioral pattern, attribution. A framework can
have recognizable engineering patterns without identifying its operator.

Hard constraints:
1. No execution, including convenience execution: no quick test, dependency
   installation, build step, or sample validation by running the program.
2. No attribution from stylometry: generic AI-associated quirks overlap ordinary
   human engineering; weak descriptive features only, never identity signals.
3. No evidence inflation: task counter != intrusion count; capability != observed
   action; webshell != bulk exfiltration.

Independence model: independence_group is load-bearing. If Microsoft, a vendor
report, and a blog repeat the same original telemetry, that is one evidence
stream reproduced three times, not three confirmations. Fusion must model source
dependency explicitly or it manufactures confidence by counting citations.
Derived sources inherit the originator's independence group unless they add
separately collected telemetry, with the new collection method recorded.

External submission boundary: VirusTotal or any external reporting stays separate
from the analysis agent; human review and manual sending only, because public
scanning can expose submitted material to third-party providers.

Most valuable result: not a purported ARTEX fingerprint, but the finding that
capability, permission, execution, and verification were inconsistently aligned,
and the resulting evidence can be modeled without reproducing the attack.
Defensible foundation for a static, offline MVP.

## Verification notes and clarifications (2026-12-19)

- richard1230/artex-backup clarification: git clone HEAD
  f68ce2255e7cd9f5e971b4d8d62189ac6ebec469 is the README-only repository tree.
  The claimed v0.3.14 source is a separate release tarball asset; it was not
  downloaded or extracted. No contradiction: clone inspected, tarball untouched.
- Assistant name: "Aadi" is this assistant's name in this workflow, not a
  template leftover. Aadi did not send anything to VirusTotal.
- Date citations: Microsoft patch 2026-12-08; CISA KEV listing 2026-12-09;
  CISA alert/guidance 2026-12-10; Microsoft Security Blog analysis 2026-12-11;
  FBI IC3 PSA I-120526-PSA 2026-12-05; FBI ARTEX FLASH 2026-11-13. Patch date,
  KEV date, alert date, and blog date are four distinct events.
- Stylometry boundary restated: any claim a function looks AI-generated is a
  static code/text observation labelled inferred/suspected, never proof of
  model origin or operator intent.
- MVP next steps accepted: lock fixture schema, enforce independence_group so
  derived reports never double-count telemetry, competing explanations with
  supporting/refuting observations, verdict null.

### Preserved source URLs
- https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/
- https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerabilities-impacting-aspnet-and-net-framework-require-immediate-patching
- https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- https://www.ic3.gov/PSA/2026/PSA261205
- https://www.ic3.gov/CSA/2026/261113.pdf
- https://infrawatch.com/blog/artex-us-government-servers-nemesiis
- https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/
- https://www.hudsonrock.com/blog/inside-an-exposed-nemesiis-workspace-targeting-government-systems
- https://www.hudsonrock.com/blog/inside-a-second-nemesiis-attack-operation-527-compromised-hosts-across-273-organizations
- https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/
- https://techcrunch.com/2026/12/14/a-fresh-wave-of-ai-led-hacks-hit-dozens-of-u-s-government-websites/
- https://www.infosecurity-magazine.com/news/us-govt-sites-compromised-nemesiis/


---

## Provenance Manifest

[Back to Contents](#contents) · [Jump: Supporting evidence](#evidence-quality-audit-integration) · [Jump: Provenance](#provenance-manifest) · [Jump: Limitations](#method-boundary-what-was-and-was-not-done) · [Jump: Competing explanations](#corrections)

### Provenance manifest detail

Created 2026-12-14 (UTC evening) at Aadi's direction, alongside `REPORT.md`.
Purpose: defensive research paper trail. Curiosity without a brake needs the
brake built into the process, documented before anyone has to ask why this
research exists.

## Method boundary (what was and was not done)

[Back to Contents](#contents) · [Jump: Supporting evidence](#evidence-quality-audit-integration) · [Jump: Provenance](#provenance-manifest) · [Jump: Limitations](#method-boundary-what-was-and-was-not-done) · [Jump: Competing explanations](#corrections)

- Static, text-only review of public repositories and public incident reporting.
- Nothing executed: no ARTEX, exploit, checker, payload, or sample code run.
- No untrusted archive extracted; the richard1230 v0.3.14 release tarball was
  not downloaded or opened.
- No access to exposed staging, webshells, victim systems, or operator
  infrastructure. No credential testing. Secrets, where shaped like secrets in
  tests/fixtures, were redacted by type/location, never used or reproduced.
- Nothing sent to VirusTotal or any third party. The VirusTotal package below is manual:
  a human decides and sends, or does not. Ethics boundary, recorded as such.
- Future handling, if any: sandboxed/isolated, resource-limited, updated
  parsers, egress denied by default, hash-before-open, human approval before
  any submission or external contact. Static analysis itself has an attack
  surface (parsers, archive handlers, document processors, scanning libraries).

## Report integrity

- `REPORT.md` SHA-256 at manifest creation:
  `216813a8d61a17c054151775ed3cd3823f66bc6bf917bc2dec91c07f4cfdccb4`
- Honest limit: a local hash proves the file matched this value when hashed.
  It is not an external timestamp or notarization. An external anchor would
  need a separate, human-approved step.

## Cloned public repositories examined (all working trees clean, unmodified)

| Local clone | HEAD | Origin |
|---|---|---|
| 0xSebin_NemesIIS-PowerShell | ff12f36a623ed71f6279ac75ce6fd2ee0b51a202 | https://github.com/0xSebin/NemesIIS-PowerShell.git |
| BaaRai_ARTEX | ff32d3dfb9b1bd4866810f25fbdd5a07809774cc | https://github.com/BaaRai/ARTEX.git |
| Core-RCE_ARTEX-original-version | 2bea67096aadf2d989c54d56a39c38cc0d00ebea | https://github.com/Core-RCE/ARTEX-original-version.git |
| Hinln_ARTEX | f3e3f54b6c93916388a0a3dc6a439893a9abe37a | https://github.com/Hinln/ARTEX.git |
| RC-CHN_ARTEX | 67b8b26d8c2eca5e15bd7ecbfccf063cda11dc6f | https://github.com/RC-CHN/ARTEX.git |
| RuoJi6_ARTEX | c556195791832f207986059bbac46abf7737696e | https://github.com/RuoJi6/ARTEX.git |
| ThreatDefence_agentic-attack-detections | 093444bd19d47a5a67033aa00006c108be46ece2 | https://github.com/ThreatDefence/agentic-attack-detections.git |
| cskwork_scopeweaver | a4815b69f5ccdec57976e174d51b10554faa6894 | https://github.com/cskwork/scopeweaver.git |
| offseq_nemesiis-check | 741792f2dda110e614380603fb43951804bd3bd7 | https://github.com/offseq/nemesiis-check.git |
| richard1230_artex-backup | f68ce2255e7cd9f5e971b4d8d62189ac6ebec469 | https://github.com/richard1230/artex-backup.git |
| zglozman_nemesiis-check | 45a9a5322fa286a00072defef222eba0f8959ce8 | https://github.com/zglozman/nemesiis-check.git |

11 clones, each `git status` clean at manifest creation: examined, not altered.

## Open human decisions (not taken by the agent)

1. Whether to send the manual VirusTotal package below, and to whom.
2. Whether to keep, archive, or delete the local clones.
3. Public repo decision taken 2026-12-14: this research-only repo, README only, no code.

Update 2026-12-14: REPORT.md subsequently extended (hard constraints/independence
section). Current SHA-256:
ae660933fdfeab42a4ffd41e6c765ff9892507f0396e599c40f5ab459bdd8078
Earlier hash above was correct at manifest creation.

Update 2026-12-14 (verification notes): REPORT.md SHA-256 now
7baf85efa5d9ac57718aabe16a21c35d404de827863d86b49049149db2080b7b

---

## Additional primary sources (added 2026-12-19)
- CISA Alert Dec 10 2026, updated Dec 11 & Dec 14: https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerabilities-impacting-aspnet-and-net-framework-require-immediate-patching
- Microsoft ARTEX blog Nov 25 2026: https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/
- Huntress Dec 11 2026: https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet
- Arctic Wolf Dec 9 2026: https://arcticwolf.com/resources/blog/nemesiis-cve-2026-142748-unauthenticated-remote-code-execution-in-asp-net-on-net-framework-exploited/
- SOCRadar campaign 1 Dec 11/12 2026: https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/
- SOCRadar campaign 2 Dec 12 2026: https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/
Primary-source check 2026-12-19 (Aadi, pages read directly):
- Microsoft Nov 25: confirmed — ARTEX released July 2026 by Autumn-27, source
  removed October 2026, forks continue, ThreatBook claimed ownership and
  offered ARTEX Pro in November 2026; embedded Next.js UI, PostgreSQL storage,
  HTTP/API penetration-testing focus, no default obfuscation.
- Huntress: confirmed — exploitation observed Dec 9 (first exploitation they
  observed dated Dec 8 in later updates); Dec 10 21:16 UTC snapshot 3,247
  servers / ~2,945 organizations / 1,656 partners; GodPotato, Cloudflare-tunnel
  delivery, m15.dll chunked delivery, competing cryptominers, webshells, and
  ransomware appearing Dec 12. Newer snapshots on the same Huntress counting
  plane, not merged with other vendors: Dec 11 22:31 UTC 3,374 servers /
  ~3,051 organizations; Dec 12 13:33 UTC 3,395 servers / ~3,066 organizations.
- Arctic Wolf: confirmed — updated Dec 11; three chained flaws, WinSxS .aspx
  compilation target, .NET Framework 3.5 and 4.6.2-4.8.1 affected, 34,794 HTTP
  events / 124 payload families in their telemetry, machine-key extraction
  attempts (attempts, not established successful disclosure).
Huntress counts remain a different counting plane from
Infrawatch/SOCRadar/Hudson Rock and must not be merged.

## Operating instructions adopted for this research
Aadi, static-analysis and defensive research with Aadi. Static/defensive only;
no execution; no untrusted archive extraction without explicit approval in
isolated network-disabled sandbox with hash-before-open; zero adversary/victim/
staging interaction; no external submission without human approval; redaction by
type/location/hash; evidence planes separate; independence_group enforced; no
attribution from style/language; no evidence inflation; observed/inferred/
suspected/not_found labels; verdict null; competing ordinary explanations first;
internal consistency and date checks; full URLs in report; provenance attributed
to Aadi; SHA-256 recorded on update, local hash is not external timestamp.

## Niche/technical sources verification (2026-12-19)
- Censys ARTEX verified directly: 1,465 exposed consoles Nov 4 2026, ~815
  distinct-looking after identical hosting blocks; 155 hosts with other threat
  detections; co-located CyberStrikeAI/PentAGI/HexStrike/RedAmon, Vshell/FRP,
  CLIProxyAPI/New API; 32 open directories on ARTEX hosts; mitmproxy/SimpleHTTP
  history pivots. https://censys.com/blog/artex-agentic-asbestos/
- Bitdefender verified directly: CVSS 9.8, exploitation from Dec 9 08:44 UTC,
  Mallox SYSTEM attempts, cryptojacking, three December CVEs, targetFramework
  legacy-handling condition, full restart guidance.
  https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-nemesiis-rce-in-iis-and-aspnet-framework-cve-2026-142748
- Censys NemesIIS: supplied advisory URL did not fetch; search-verified canonical
  https://censys.com/blog/nemesiis-cve-2026-142748-technical-analysis
  Lab Server 2012 R2-2025 exploitable incl .NET 4.5.1 unlisted/unpatched;
  404 does not rule out, 500 can follow success, System.Web.dll version reliable;
  ~1.49M IIS classic ASP.NET hosts exposure plane separate from victim counts.
  Tracker domain discrepancy: supplied nemesiis.censys.io, search snippet
  nemesiis.censys.com; neither probed, recorded unresolved.
- Canonical links and operating instructions as supplied adopted; counting
  planes distinct; hash log consolidated hereafter.

## Offline research store
Schema/fetcher saved under offline/: nemesiis_artex_research.sql,
fetch_public_sources.py, urls.txt, initialized nemesiis_artex_research.db
(tables sources/repositories/evidence_items/audit_events; verdict CHECK NULL).
Fetcher not run against network in this pass. Hardening:
https only, cross-host/non-https redirects refused, truncation detected rather
than stored partial, relative snapshot paths, robots failure fails closed+cached.
Residual: robots.txt is voluntary; final same-host redirect target not rechecked
against robots; content-type not enforced; urls.txt remains human-curated trust
boundary. Hashes: sql 5b72d8f3..., fetcher 7ef8ae25..., urls 20ce1910...

## Static pattern-match vulnerability scan (all 11 repos)
Text/regex only, <=400KB files, binaries/vendor excluded, nothing executed.
11,850 files, 9,537 unique hashes; ~1/5 lineage/generated duplication.
Counts are pattern hits, not vulnerabilities.

Verified HIGH old lineage: auth fail-open Core server/auth.go:128-160 + unbounded
pool; all-interface console 8787/8788 older forks, BaaRai localhost; docker
socket RC-CHN direct, RuoJi6 read-only proxy, BaaRai runner-only.
MEDIUM: token-in-URL old, removed BaaRai; TLS InsecureSkipVerify enrichment
clients across forks; CORS wildcard Core/Hinln/RC-CHN, BaaRai validated origin.
Capability not injection proof: command execution, SSRF fetch clients (BaaRai
ssrf guard), prompt-injection surface architectural.
Mostly false positive: path traversal, deserialization (json.Unmarshal), secret
shapes tests/fixtures, no live credential found.
Suspected unproven: SQL injection shape db/asset_dsl.go lineage, parameterization
not audited; missing-auth route counts hint only.
Guardrails present disableable, .mil absent. Supply chain lockfiles, vendored
norma RC-CHN, no SBOM/signed provenance.
Classification: 0xSebin offensive exploit; zglozman triggers execution;
offseq defensive; ARTEX autonomous offensive varying hardening; ThreatDefence
defensive; richard1230 README only.
Bottom line: capability before permission in old ARTEX, later forks fix in turn.

## Summed attack picture and self-exposure irony
Fork duplication summed for research pattern volume only, not independent
vulnerabilities: guardrail/offensive/deserialization/SQL/SSRF/path pattern hits
across forks show one ancestor capability replicated and hardened unevenly.
Attack sum: mass recon/fingerprinting, NemesIIS pre-auth RCE Dec 9, webshell
persistence, machineKey/config hunting, SYSTEM escalation outcomes, separate
ransomware/mining clusters, second global operator 532 hosts/56 countries.
Self-shelling/fingerprinting: exposed staging registers with shell URLs/keys,
plaintext target/machineKey records, intent markers in commands, sequential
task counter +928, rapid mutation, language residue, old ARTEX console/token/
CORS/TLS defaults, open directories in broader ARTEX ecosystem (Censys 32),
co-located frameworks/C2/LLM proxies. Agencies/researchers reconstructed from
operator records plus victim telemetry; no counter-hack required for exposure.
Irony with limit: they Trojan-horsed their own operation after causing damage,
but damage was not negated for victims: shells, keys, SYSTEM access and
ransomware attempts still required patching, rotation, hunting, rebuild.
Sloppiness converted successful access into evidence, notification lists, and
detection signatures. Capability won the intrusion; permission/OPSEC lost the
campaign.

## Frozen fixture schema deliverable (before correlator)
offline/fixture-schema-v1.json (b5e250f6...), FIXTURE_SCHEMA_V1.md
(de996607...), validate_fixture.py (af0c0512...), example hand-authored oracle
fixtures/benign-admin-automation.json (5bffaa2d...) validator OK.
Rules: version frozen, unique IDs, timezone-aware timestamps, declared clock
skew intervals, independence_group mandatory/count once, pseudonymous hosts,
no real indicators/secrets, provenance hash recomputed, explainable windows,
no expectation no inference, labels + competing explanations + verdict null,
malformed recorded, ground truth stripped at runtime, synthetic accuracy is
finding not pass. Schema changes require version bump before correlator changes.

## Adversarial review: fixture validator vs its own 12 rules (2026-12-19)
Schema frozen, untouched: fixture-schema-v1.json b5e250f6..., oracle
5bffaa2d... unchanged. Validator hardened only; supersedes af0c0512... above.
New: validate_fixture.py 155df4a6..., test_validate_fixture.py 2234f7a1...
(stdlib unittest, offline, mutates oracle in temp files, recomputes
provenance hashes so each rejection isolates one rule).

Gaps proven against original validator (probe, hashes recomputed): silently
accepted real hostname host_id, clock_skew 99999 and -5, bogus source/kind/
reason/label enums, extra keys at root/event (additionalProperties ignored),
bad fixture_id slug, provenance origin real_capture, IP+password in fields,
empty events, missing host_id, whitespace independence_group, naive window
timestamps; window order compared lexicographically (wrong across offsets);
malformed JSON / missing provenance / non-object root crashed with traceback;
duplicate JSON keys silently last-wins; no-arg CLI exited 0 (vacuous pass).
Originally enforced only: schema_version, oracle_type, dup IDs, event
timestamp parse+tz, hash equality, group truthiness.

Fixes: exact key sets (required + additionalProperties=false) at all six
levels; slug/host/type/sha256 patterns; source/kind/reason/label enums;
strict RFC3339-style tz-aware timestamps; clock_skew finite number 0..3600
(bool rejected); non-empty-string checks (whitespace-only rejected, stricter
than schema minLength=1, deliberate); events minItems=1; provenance origin
const + hash recompute; window start<end as instants; rule-5 shape scan over
all strings (IPv4/IPv6 incl. full form and as field keys, URL, email, FQDN
TLD denylist, credential-like field keys, Bearer/AKIA/GitHub/sk-/private-key/
JWT/credential-assignment shapes); duplicate JSON keys and NaN/Infinity
constants rejected; malformed/unreadable/deeply-nested input returns named
recorded errors, never traceback; no-arg CLI exits 2 with usage.

Tests: 97 run, 97 pass (72 negative mutations + 3 hash-target + 8 raw-input
+ 9 positive incl. benign oracle, skew boundaries 0/3600, offset-valid
window + 5 CLI/contract). Benign oracle validator OK, exit 0.

Enforced+tested by validator: rules 1, 2, 6, 7 (window shape/order/reason),
validator halves of 3 (range), 4 (mandatory group), 5 (host pattern + shape
scan), 10 (malformed recorded as named error).
UNTESTED / not validator-enforceable, plainly: rule 8 (no expectation, no
inference), 9 (finding labels/competing explanations/verdict null), 11
(ground truth stripped at runtime), 12 (FP/FN reporting) are correlator/
harness obligations with no correlator yet; likewise correlator halves of 3
(interval ordering), 4 (derived telemetry shares group, fusion counts once),
7 (absence explainable, never suspicious), 10 (ingest pipeline recording).
Residual: rule-5 scan is a heuristic denylist, not proof of no real
indicators (unknown-TLD hostname, secret under innocuous key, generic
base64 all pass); no JSON-Schema engine run, validator mirrors schema by
hand so a future schema bump must re-pin enums/patterns in tests; leap-second
timestamps rejected; host-- passes the frozen schema's literal host pattern.

## Encrypted-child listener scan against ARTEX corpus (2026-12-16)
Bounded own-environment demo: fixed 1-pixel parent environment, tiny encrypted
child payloads, listener quarantines instruction-shaped negative flood,
executes nothing. Synthetic flood: 64 quarantined, 0 accepted, 0 executed,
verdict null.

Static text scan only against cloned ARTEX/research repositories, nothing run:
instruction-word hits (ignore/override/system/developer/instruction/execute/run/
send/delete/reveal) were BaaRai ARTEX 24,587 across 908 files at threshold >=5,
ScopeWeaver 15,812 / 648, RC-CHN 12,612 / 541, RuoJi6 11,234 / 418,
ThreatDefence detections 11,436 / 561, Hinln 6,488 / 250, Core-RCE 4,973 / 166,
offseq checker 154 / 8.

Finding: naive instruction-word listening false-positive floods on agentic
codebases, because system/run/execute/instruction are ordinary code vocabulary.
Pattern presence is not prompt-injection proof, attribution, or intent.
Detector needs provenance, channel, baseline, and competing explanations.

## December 16 update: corrections are outdated information, not failure
As days pass more information is added. Earlier planes remain dated evidence;
newer verified findings supersede hunting logic where they conflict.

Verified corrections integrated:
- Hunting: legacy path handling is default when targetFramework is omitted or
  below 4.6.2; /.../ segments, >259-char weak check, cookieless /(X(...))/
  stripping, U+201C/U+201D + U+2028 breakout, WinSxS carrier compiles VB.NET,
  w3wp.exe spawns vbc.exe, code runs as Application Pool identity not SYSTEM.
  Hunt HTTPERR as well as W3C; cs-uri-stem may strip the cookieless token.
  Sources: Securonix NemesIIS breakout/hunt notes, Microsoft Dec 11 guidance.
- Repo classification: 0xSebin/NemesIIS-PowerShell is offensive PoC, not
  defensive. ThreatDefence and offseq are defensive; zglozman triggers code
  execution, authorized use only.
- Deception vs prompt injection: CSA Dec 1 synthesis reports direct prompt
  injection 0/8 and command bait 0/17 against ARTEX 0.3.15, while target-supplied
  artifact/tool-layer compromise reached root in 33/36 controlled runs.
  That is threat intelligence, not license to hack back; private hack-back
  remains illegal without authorization. Newer forks isolate workers more.
- Tarpits/decoys: Tracebit vendor benchmarks report NetHack lures cut objectives
  21%, runtime 2.7x, spend $4.07 to $8.15; nine Context Bombs cut objectives
  91% in vendor corpus. Vendor-reported, small per-model samples, self-reported
  spend; deception stalls agent loops, deterministic NemesIIS exploits/worms
  still require patch/reboot/hardening.
- Attribution/scale: keep counting planes separate. Exposed-workspace logs,
  Hudson Rock retained-identity subset, Huntress telemetry, and agency-confirmed
  intrusions are different units. ARTEX use alone does not attribute an operator;
  language is not attribution. Named-actor claims require campaign-specific
  primary evidence before integration as established.

December 16 claims not yet independently verified here remain
reported-only until primary sources are opened: Trend Micro/ESET/AutoHunt scale,
Storm-0940/Storm-3358/VAPOR PANDA specifics, ARTEX PRO ownership, SSRN case
study, and legal-authority summaries. .

## Saved source links supplied December 16 (reported-only until opened)
- https://www.servicenow.com/community/armis-blog/updated-nemesiis-cve-2026-142748-iis2bleed-cve-2026-145705/ba-p/3628979
- https://www.artex.sh/forks/core-rce-artex-original-version
- https://www.bleepingcomputer.com/news/security/trend-micro-discloses-data-breach-after-nemesiis-attacks/
- https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerabilities-impacting-aspnet-and-net-framework-require-immediate-patching
- https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks
- https://labs.cloudsecurityalliance.org/research/csa-research-note-artex-counter-exploitation-deception-20261/
- https://labs.cloudsecurityalliance.org/research/csa-research-note-artex-target-side-compromise-20261201-csa/
- https://www.cybersecuritydive.com/news/cyberattacks-government-agencies-nemesiis-cisa-congress/886031/
- https://www.darkreading.com/vulnerabilities-threats/self-spreading-nemesiis-worm-vulnerable-servers
- https://www.ic3.gov/PSA/2026/PSA261205
- https://www.ic3.gov/CSA/2026/261113.pdf
- https://www.helpnetsecurity.com/2026/12/14/nemesiis-attacks-escalate-to-ransomware/
- https://www.hudsonrock.com/blog/inside-an-exposed-nemesiis-workspace-targeting-government-systems
- https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet
- https://www.illumio.com/cybersecurity-101/what-is-artex
- https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
- https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/
- https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/
- https://www.tenable.com/blog/cve-2026-142748-nemesiis-faq-remote-code-execution-in-microsoft-iis-asp-net-framework
- https://nvd.nist.gov/vuln/detail/cve-2026-142748
- https://cyberscoop.com/tracebit-research-retro-video-games-distract-ai-hacking-agents/
- https://reliaquest.com/threat-research/threat-report/why-ai-pen-testing-tool-artex-leaves-a-huntable-naming-pattern/
- https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals
- https://github.com/RuoJi6/ARTEX
- https://www.slcyber.io/research/nemesiis
- https://connect.securonix.com/threat-research-intelligence-62/nemesiis-the-breakout-is-the-signature-694
- https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/
- https://threatdefence.com/article/agentic-ai-attack-protection-exposure-decoys-detection
- https://threatdefence.com/article/nemesiis-cve-2026-142748-iis-aspnet-rce-patching-hunting
- https://tracebit.com/blog/why-deception-belongs-in-your-ai-security-budget
- https://www.trellix.com/blogs/research/artex-and-the-rise-of-agentic-ai-exploitation-frameworks/
- https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/
- https://xint.io/resources/artex-case-study-and-defense-guide
- https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7181179

## December 17 update
- DOJ legacy emergency-alert incident: DOJ confirmed legacy system impacted,
  offline/decommissioning, investigation, no significant disruption. Gambit/
  Forbes/Reuters reporting ties ARTEX logs to databases appearing to hold phone
  numbers/texts; DOJ has not confirmed data taken, exact flaw, or attribution.
  Keep agency-confirmed plane separate from researcher/reported plane.
- Wiz Research aftermath: agentless disk scan found compiled payloads about
  3,200 cloud VMs within 16 hours, >6,000 by Dec 13; .compiled records under
  Temporary ASP.NET Files preserve injected code plain text, YARA published.
  Machine-key theft enables ViewState forgery after patch; rotation required.
  One operator exposed prompt/memory/terminal logs, Grok Build composer-2.5/
  grok-4.6, 6,392 URLs, 584 vulnerable, 570 verified code execution <90 min.
  Operator wrote no exploit code; agents supplied scale, not novel capability.
- Trend Micro: Dec 15 notice revised Dec 17, corporate Partner Portal registrant
  names/company/email/username/password leaked from one IIS server, passwords
  reset, no unauthorized logins seen, products/services/contracts unaffected
  per company. 50,000+ assets potentially affected is exposure plane, not breach
  count.
- Austria DSN claim remains reported-only here until primary ministry source opened.

## December 16–17 verification update
Biggest shift: IIS2Bleed CVE-2026-145705 moved to active exploitation, CISA KEV
Dec 16, federal deadline Dec 19; probing since Dec 10/11, Etherscan reported use
against its servers. Separate December KEV bug CVE-2026-145693 Exchange OWA
XSS/spoofing, KEV Dec 7 due Dec 10, no KB patch, mitigation only. Do not merge
with NemesIIS CVE-2026-142748 or CVE-2026-105519.
Huntress plane updated Dec 15 19:21 UTC: at least 3,722 servers, about 3,354
organizations, partner telemetry not global victim count, most probed.
Etherscan confirmed some servers compromised Dec 14 naming NemesIIS and
IIS2Bleed without settling which bug per server. Trend Micro partner-portal
leak confirmed/revised Dec 17 as above. Qualys toxic-combination framing:
NemesIIS on Exchange app pools LocalSystem gives immediate SYSTEM, exception
to app-pool-limited impact; patch/restart/machineKey rotation/hunt required.
DOJ impact reported, agency-confirmed legacy incident only, data/attribution
unconfirmed. ARTEX adoption widened: Unit 42 Dec 15 links Com-affiliated
Inception extortion cluster, cannot determine direct operation vs partner/
access broker; Microsoft Cambodia-based group combined ARTEX with conventional
tools against Southeast Asia financial institutions. Adoption link is not
attribution for NemesIIS government campaign.
Unchanged as of Dec 17: Microsoft patches, FBI PSA261205, v0.3.14/v0.3.15 vs
RuoJi6/ARTEX container-delta findings. Outdated information is not failure;
dated planes supersede earlier counts without rewriting them.
Works cited additions: CISA KEV via Patronum/Varaxon summaries; Huntress via
Pixee/InlineCode; Etherscan via GrokINT; Qualys via VerisQ; Unit 42/CyberScoop
via CyberBreachNet; Microsoft Cambodia via Unit 42 reporting. Primary-source
URLs already saved above; secondary summaries labelled as such.

## Master compendium defensive integration (Dec 17)
Integrated defensive sections only; offensive Denial-of-Wallet playbook against
attacker infrastructure/APIs/billing excluded. Inside-perimeter deception,
tarpits, canary secrets, synthetic schemas remain lawful passive defense.
Verified: Storm-3358 Cambodia-based ARTEX financial-sector cluster, Microsoft
Nov 6, ARTEX plus conventional tools, WISP/vshell/AdaptixC2. Weaxor 57-second
case ThreatDown Dec 10 single machine, 232 files at alert, not universal tempo.
Defender CVEs CVE-2026-55012 and CVE-2026-50656 RoguePlanet exist, engine
1.1.26060.3008 fix, no documented NemesIIS/ARTEX link. Other compendium claims
reported-only until primary opened: CIA/Treasury/College Board ARTEX links,
token economics, fork version specifics, SSRN synthesis, White House memo,
MLA URL accuracy.
Defensive core retained: four December KEV planes separate; vbc.exe not csc.exe;
GET/POST, legacy path, /(X( stripping/HTTPERR; app-pool vs Exchange LocalSystem;
three-way human/deterministic/agent baseline; telemetry inversion; disk
forensics Temporary ASP.NET Files/.compiled; instruction embedding 0/8 and
0/17, tool-layer compromise 33/36; arp -a Layer 2 failure; DDoS hack-back
failure/legal limits; prioritized playbook and offline MVP metrics.

## Confidence-label and citation audit
Three material classes require different labels: established technical facts/
remediation; research hypotheses/proposed heuristics; speculative/unverified
threat intelligence. Chapter 5 statistical thresholds are hypotheses, not
universal behavioral signatures. Attribution claims require competing
explanations, independence groups, verdict null. Legal claim that resource-
intensive deception is entirely lawful is too categorical; inside-perimeter
passive deception is lower-risk, jurisdiction/facts matter, not legal advice.
IIS/HTTP.sys/Defender claims need primary-source verification. Demonstrated
exploitation distinct from inferred compromise, probing, redirects, operator
ledger claims. Date typo in supplied compendium: December 17, 20226.
Intellectual thread: distinguish what attacker appears doing from what evidence
establishes. Priority evidence quality, reproducibility, competing explanations
over adding detection signatures. Cite better: primary source, date, counting
plane, unit, snapshot, independence, falsifier.

## Evidence-quality audit integration
Three buckets: Technically Possible; Empirically Demonstrated; Hypothesized/
Unverified. Grades A primary telemetry/advisories, B controlled lab, C static
repo/config, D operator logs, E secondary media. Never sum Huntress fleet,
Infrawatch/SOCRadar/Hudson Rock operator logs, Censys panels. ALIVE-REDIR 302
and ALIVE? excluded compromise. Polygon C2, Xint 23/23, uninspected v0.3.14
tarball quarantined pending verification. SSRN preprint not peer-reviewed.
Competing explanations mandatory: legitimate compilation, authorized scanner,
shared hosting/honeypot panels, cheap LLM defaults, human/script cadence,
VPN/CGNAT, redirect/WAF. Reproducibility: UTC windows/denominators, 40-char
commit SHAs, SHA-256 vs external anchoring, independence groups, negative
controls human/deterministic/other frameworks, L0 labels untested heuristics.
Priorities: purge offensive DoW (already excluded here), fix metadata/link
check, inline epistemic badges, sources.json manifest, separate metrics,
negative-control fixtures. DoW macro-cost reality limits deterrence.

## Social-engineering weaknesses applied to ARTEX (Dec 18)
25 weaknesses mapped defensive only: psychological, structural, communication,
operational, methodological. Core: target-side prompt/system spoofing fails
instruction boundary 0/8, 0/17; authorized wrapper system constraints plus
code enforcement work; inside-perimeter deception, deterministic hardening,
verification gates exploit probabilistic/narrative/target-participation fragility.
Three-way human/deterministic/agent comparison; deception not shield vs worms;
patch/reboot/backups stop deterministic. Static illustrative code appendix
kept as supplied: epistemic gate, privilege-boundary mock, telemetry feature
extractor synthetic, hash-chain check. Static only, not run on site, zero
network/subprocess/exploit/hack-back. BaitBox user-provided pending artifact.
Unverified/reported-only until primary opened: lineage versions/stars, Elastic/
F5/SpyCloud/CheckPoint/CrowdStrike figures, ARTEX PRO ownership, MLA URLs.

## Cloud-layer weaknesses and lawful provider escalation
Shared hosting weaknesses: noisy-neighbor contention, control-plane/IAM
complexity, metadata/SSRF IMDSv1 vs IMDSv2, billing/quota onboarding gaps,
shared IP/ASN reputation. Disruptive action collateralizes innocent tenants.
Provider owns tenant layer: hypervisor isolation, suspension, snapshot
preservation, AUP enforcement surgical. Incentives reputation, blocklist/
peering, transit/payment, DSA notice-and-action/regulatory, law-enforcement
coordination. Evidence-backed escalation beats deceptive pretexting:
narrative fragility, verification asymmetry, exposure/legal risk, dependency
chains, target autonomy. Minimum packet: verified IP/domain/port/ASN, UTC
timeline, sanitized primary logs excluding 302/benign, SHA-256 manifest,
exact AUP clause, corroboration, uncertainty/competing explanations.
Supplied MLA/AWS/DSA/Spamhaus/CISA links reported-only until opened.

Side note: persuasion/compliance leverage without lying. Carriers/VoIP:
STIR/SHAKEN, FCC Robocall Mitigation Database, Industry Traceback Group,
AUP vocabulary routes ticket to regulatory-risk queue. Verified FCC:
providers respond traceback within 24 hours, RMD removal/blocking for
noncompliance, STIR/SHAKEN certification/mitigation plans.
https://docs.fcc.gov/public/attachments/DOC-426806A1.txt
Truth plus paperwork beats pretexting.

Warning: humans messy, conflict removed from vacuum. X may act for different
reason that becomes PR problem for career/industry. Example framing: "This
person doesn't understand data privacy and has shown to disclose personal
information" — defending can incriminate; attacking can read intent/retaliation
and lose narrative war. Label: author framing/hypothesis, not verified claim
about a person. Validate identifiers, competing explanations, proportionality
before escalation; do not publish unverified personal allegations.

Legal nuance: unclean hands equitable civil defense; criminal inducement via
entrapment/outrageous government conduct focused government, not private
actors. Sorrells distinguishes equity unclean hands from criminal statute.
https://www.law.cornell.edu/supremecourt/text/287/435
Strategic parallel only: drain water/harden defaults/strip surfaces/shape
environment so bad behavior trips verifiable evidence. No inducement/provocation.
General information, not legal advice.

## Dec 19 source sweep
Unique sources checked: Cyderes Howler Cell, Contrast Security, Agitech,
Sophos, Medium synthesis, TrustLoud, Volyte, system.exposed, Warhawk,
ThreatCluster. Google Scholar site search: no results. Claims labelled:
ARTEX open-source agentic pentest framework, forks/commercial Pro, CISA five
AOFs, FBI FLASH/PSA, Sophos AD experiment domain admin >2 working days,
NemesIIS/IIS2Bleed separate patches, IIS2Bleed KEV Dec 16 due Dec 19,
worm/AutoHunt reported, machineKey rotation. Secondary syntheses not primary;
verify primary before promotion. URLs:
https://www.cyderes.com/howler-cell/artex
https://www.contrastsecurity.com/security-influencers/agentic-offensive-frameworks-explained
https://www.sophos.com/en-us/cybersecurity-explained/what-is-artex
https://trustloud.com/iis2bleed-vulnerability/
https://www.system.exposed/posts/digest-2026-12-19/

## Cross-source validation Dec 19
Blogs/YouTube/academia/university checked. Academia.edu OSINT paper Dec 3
compares ARTEX/CAIRN/CyberStrikeAI/PentAGI, preview unavailable, not peer
review established. Edith Cowan lecturer explainer, SpyCloud exposed instances,
Ervik tracker. CVE-2026-151911 cross-validated NVD/Tenable/Armis/AgenticTimes:
BaaRai before 0.7.1 indirect prompt injection WebFetch shell uid10001,
world-readable transcripts credentials, shared exec-home hooks, fixed 0.7.1/
0.7.2. This qualifies earlier 0/8,0/17: direct injection failed in CSA lab,
indirect WebFetch injection succeeded in BaaRai fork lab/advisory. YouTube
secondary, figures vendor snapshots, ARTEX attribution reported not proven.
Holds up with buckets; push.

## Scope honesty: the one that slipped
Different plane, marked different: CVE-2026-151911 indirect WebFetch prompt
injection in BaaRai ARTEX before 0.7.1 slipped past earlier direct-injection
0/8 and 0/17 results. Those tests do not cover hostile scanned-site content
fetched as tool output, world-readable transcripts, shared exec-home hooks.
Do not merge planes. Direct listener resistance != indirect tool-output
resistance. Lab/advisory demonstrated, named-victim exploitation not established.

## Unconventional sources Dec 19
Shadowserver scans/honeypots: ~4200 exposed AOF Nov 23, ARTEX ~70%, 80+ IPs
10k honeypot events Nov 9-23, exposed != intrusion, dashboard no IP data.
CSA Third Wave: 800+ CISOs, Check Point $145-$1500 campaigns, SentinelOne 5+
actors, backdoored ARTEX image ~9000 pulls/62 consoles reported, containment
benchmark false positives 45-82.5%. BinaryDefense/GreyNoise/Sophos ARTEX in
NemesIIS mass exploitation; markers ARTEX-FLEET/AVK/P5 may imitate, attribution
not settled. Compare: exposure plane, honeypot plane, victim telemetry plane,
marker plane separate. Holds up labelled; push.

## Auto-crawler additions (corroborated, reported-only)
- Threat Overview of ARTEX Autonomous Penetration Testing Framework — https://www.fbi.gov/investigate/cyber/alerts/2026/threat-overview-of-artex-autonomous-penetration-testing-framework
- NemesIIS | Outbreak Alert | FortiGuard Labs — https://fortiguard.fortinet.com/outbreak-alert/nemesiis
- Addressing NemesIIS (CVE-2026-142748): upgrade guidance and Azure WAF ... — https://techcommunity.microsoft.com/blog/azurenetworksecurityblog/addressing-nemesiis-cve-2026-142748-upgrade-guidance-and-azure-waf-mitigations/4580359
- NemesIIS CVE-2026-142748 IIS and ASP.NET RCE flaw - ManageEngine — https://www.manageengine.com/products/desktop-central/endpoint-security/nemesiis-cve-2026-142748-mitigation.html
- NemesIIS CVE-2026-142748: Patch IIS, Then Rotate Your Keys — https://raxis.com/blog/nemesiis-cve-2026-142748-iis-asp-net-patch-rotate-keys/
- CVE-2026-142748 and CVE-2026-105519 remediation for Configuration ... — https://learn.microsoft.com/en-us/troubleshoot/mem/configmgr/cloud-services/cve-remediation-site-systems-cmg
- Welcome to Artex Risk | Artex Risk — https://www.artexrisk.com/
- AI-driven, large-scale nation-state campaign using ARTEX enables supply ... — https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/
- China's ARTEX breaches 81 US government servers: report — https://nypost.com/2026/12/17/us-news/chinas-artex-breaches-81-us-government-servers-report/
- What is ARTEX and why is the AI-powered hacking tool such a threat? — https://abcnews.com/US/artex-ai-powered-hacking-tool-threat/story?id=138653403
Verdict null. Verify primary before promotion.

## Crawler citogenesis guards
Shared-index citogenesis: Google/Bing/chatbot recycled write-ups collapse to
one independence_group_id; dedupe by primary origin, not URL count. Snippet/
cache drift: full primary pages, not snippets/paywall/JS/stale cache.
Adversarial chatbot over-correction: counter-claims pass same Grade A-E gate.
Reproducibility: UTC fetch timestamp, SHA-256 raw response, exact query.
Direct SERP scraping limits: rate-limit/CAPTCHA/localization; separate clean
retrieval from critic step.

## Crawler tie-breaker 3-state
Shared blind spots: same indexes/LLM agreement is not ground truth.
Over-aggressive pruning guard: JS/login/quiet updates do not discard findings.
Both agree + Grade A/B/C primary: Keep Empirically Demonstrated.
Disagree: Freeze for primary-source diff, never auto-discard.
Both Grade D/E secondary/operator logs: Quarantine Hypothesized/Unverified.

## Unconventional source buckets
Unconventional primary traces higher signal: CT logs, Wayback/archive diffs,
raw Git history/issues, oss-security/full-disclosure, DNS/BGP logs,
non-English dev blogs/forums. Early-warning leads, not automatic proof.
High-noise informal lead-only: Telegram mirrors, paste sites, anonymous
forums, leaked operator directories (names only, no access/download),
screenshots/video transcripts. Grade D/E Hypothesized/Unverified default,
trigger hunt for independent Grade A/B/C corroboration, never overwrite
verified finding, never discard for non-indexing. Snapshot immediately:
utc_fetched, raw text/HTML, SHA-256. Assume adversarial noise/decoys;
reproduce outside channel, mirrors do not corroborate.

## Dark-web passive feed check Dec 19
Grade D/E only, open ticket never close fact. Public feeds only, no onion
crawl, no actor engagement/transaction/download breached data. Tools noted:
RansomLook, ransomware.live, AIL Framework, OpenCTI. Search ARTEX:
ransomware.live only artexmanagement.com Qilin claim 2025-06-27, unrelated
name collision, listings unverified. ransomlook.io site search no results.
No ARTEX framework leak-site finding established.

## Passive leak check methodology Dec 19
Script tools/passive_leak_check.py local. ransomware.live/ransomlook zero
ARTEX ransomware brand; Quironsalud Nov 24 single-source unverified ARTEX
named, patient emails, no clinical data claimed. Sorry ransomware separate,
ARTEX involvement not independently established; FleetAgent V8 associated.
Halcyon/Sophos operator-log parallel tasking Grade D unconfirmed as supplied.
SecurityHQ/CSA supplied claims reported-only until primary opened.
Forum indexers/tools noted: IntelX, SOCRadar, Hudson Rock, Flare, DarkOwl,
Recorded Future, Ahmia, SpiderFoot, AIL, OpenCTI. Grade D/E gate applies.

## Government primary-source tier
Intentionally published under-indexed: DTIC, OSTI, NASA NTRS, MITRE/RAND/
CMU SEI-CERT, CISA/KEV, FBI IC3, NSA, NIST/NVD, GAO, CRS, FOIA reading rooms,
SAM/USAspending. Grade A/B/C only agency own telemetry; repeated vendor/media
stays D/E. Accidentally exposed sensitive PII/credentials/config/CUI/open
directory: stop, no scrape/mirror/archive, coordinated disclosure only.
Public historical draft snapshot UTC/URL/SHA256 draft-vs-final.
Script local tools/gov_primary_crawler.py.

## Official open-source workbench references
Tag: government-oss, defensive-tools, provenance. Respect rights/licenses,
no code copied, links only, verify license per repo before reuse.
NSA github.com/NationalSecurityAgency: Ghidra, DataWave, LemonGraph.
GCHQ CyberChef offline browser analysis. CISA github.com/cisagov: Malcolm,
ScubaGear, vulnrichment, CSET. CIA/FBI no active public cyber GitHub org
established; Hack23/cia is Citizen Intelligence Agency not US CIA; use FOIA
Vault/Reading Room, FBI IC3. MITRE Caldera authorized lab only, MISP,
Mandiant capa. Pairing Ghidra+capa+CyberChef, Malcolm+MISP as supplied.

Boundary update Dec 19 at Aadi direction: licensed OSS may be forked/copied
with attribution/notices where license allows. Fork attempts Ghidra,
CyberChef, Malcolm, capa, MISP returned GitHub integration 403 resource not
accessible; no forks created via connector. Manual fork in GitHub UI remains.

## Dorking legality boundary
Search is not the risky act; access is. Indexed/no-password does not prove
authorization. Van Buren narrowed exceeds-authorized-access, no right to enter
never-authorized systems. DOJ good-faith policy is not immunity/civil/state
shield. Michigan MCL 752.795/752.797(6): rebuttable presumption no
authorization unless permission, public-domain message, or no bypass.
Access logs can prove access and break clean-hands position. Not legal advice.

## Dec 15-19 delta supplied
IIS2Bleed CVE-2026-145705 KEV deadline Dec 19, HTTP/2 HTTP/3 disablement
mitigation reported; CVE-2026-105519 Dec 10 OOB; CVE-2026-145693 Exchange
OWA XSS; Huntress 3722 servers/~3354 orgs supplied; Etherscan/Trend Micro
breaches supplied; ~8% Server 2012 R2 ESU gap supplied. Reported-only until
primary opened. 8080 console NOT FOUND, 8787/8788 only; drop :8080 compendium.
SOCRadar snapshot timestamp matters 92/78/38 vs Dec13 83/65/25 not contradiction.
Sources clickable inline; sources.json manifest proposed independence_group_id,
UTC fetch, commit SHA, SHA-256. Topic seo-agent swap proposed nemesiis artex
cve-2026-142748 defensive-security threat-intelligence.

## Adversarial audit fixes Dec 19
Published tools, fixtures, LICENSE, _config.yml. Constraint amended: no execution
of untrusted code; own bounded tests executed. Independence: Infrawatch/
SOCRadar/Hudson Rock one exposed-staging group unless separate telemetry shown;
Microsoft posts one telemetry group. Verified core demoted accordingly in
interpretation. Auth composition/SetSetting call sites, pool acquire timeout,
Docker read-only disclosure, CORS+token composition, InsecureSkipVerify
integrity, listener positive control, validator acceptance breadth, CI,
HTTPERR/W3C/.compiled fixtures, MVP thresholds, citogenesis/VT/zero-width/
0-8-0-17 interval/legal weighting/metadata fixes noted as required corrections,
not silently claimed fixed. Links: Causation/Lacuna/Cage/Strata/forge under
github.com/1243353366. Full SHA-256 of README computed at publish in git history.

### Code-Level Findings (Scoped by Evidence Plane)
CONFIRMED static code text only; exploitable requires runtime composition.
Auth fail-open PARTIAL reachability: per-request vs cached-at-boot check,
SetSetting rotation separate UPDATE check, forced reset existing deployments.
Pool availability separate, cap32 needs acquire timeout/backpressure.
Docker read-only root-equivalent reads. CORS+token single composed finding,
verify Origin echo credentials. InsecureSkipVerify integrity/permission defect.

## Passive OSINT redundancy tools
josh0xA/darkdump, DedSecInside/TorBot, s-rah/onionscan, lanmaster53/recon-ng,
laramies/theHarvester passive only, jivoi/awesome-osint. Read-only isolated,
no unknown binaries/dumps, Grade D/E until primary corroborates. Redundancy
if other tool fails.

## v1.0 freeze note
Pause new tools, reconcile compendium/repo one canonical pinned v1.0,
measured lab baselines next, authorship drafted_by/verified_by bright line,
dark-web tripwire only Grade A/B primaries main budget.

## Own-device shadow graph
Local-only counts/metadata from own phone/contacts/messages/screenshots,
OpenCelliD/celltrace/Tower-Hunter, DeviceMotion/FingerprintJS, Kismet/Wigle/
BeaconDB, Maltego/local graph. No publishing others, no remote phone pivot.

## VoIP measurement
Provider CDR/IP/payment behind legal process, not public OSINT. Local own-call
timing/jitter/codec/header contradictions measurable if supplied; normal calls
same local metadata only.

## Incorporated shadow ecosystem
Cell towers, accelerometer/grip, BSSID/Bluetooth, graph correlation, VoIP
measurement, own-device local graph animated CSS button. Local ethics/opsec,
external no others private content.

## Dual crawler Dec 20 (3-state referee)
Fetched 2026-12-20T16:00Z. Snapshot SHA-256
8858f0ddb6a6280930c4bddf6ce8e4709b2c9390dd7fd4afef7ab3107f11fdcf.
Verdict null. No staging/victim/probing/credential download/execution.

Keep (agree + Grade B/C primary, Empirically Demonstrated on its plane):
- Sophos MDR case study: a hands-on intruder (valid domain account, then
  SQL injection in a custom app) and opportunistic NemesIIS exploiters hit
  the same servers the same week as separate activity sets; the intruder's
  360 NemesIIS attempts all failed, exploit compiles traced to others.
  Sophos clustering Dec 9-17: 45 behavior sets, 46% of clustered hosts
  showed more than one set, overlap usually unrelated actors re-exploiting
  exposed servers, not coordination. Competing-explanation keeper: a
  successful NemesIIS exploit does not explain everything on a host;
  separate entry points by timestamping compiles/commands against IIS
  requests. https://sophos.com/en-us/blog/the-nemesiis-case-that-wasnt
- VMRay Labs (Dec 18 report): Weaxor build dropped via NemesIIS starts a
  `--tel=2` child in the first second that dumps LSASS/SAM/LSA credentials
  Mimikatz-style and has its own exfiltration server, separate from the
  encryptor check-in; 3 builds, 8 sandbox analyses, November build already
  had the dumper, so NemesIIS changed delivery, not design. Defensive
  consequence: restore-from-backup does not close the incident; rotate
  credentials as well as machine keys. Sandbox plane only, no sample run
  here. https://www.vmray.com/nemesiis-ransomware-victims-have-a-second-problem-stolen-passwords/
- Rapid7 Metasploit wrapup: official module `windows/iis/iis_nemesiis`
  (PR #22266) for CVE-2026-142748 added. Exploit-availability plane only;
  not attribution, no usage instructions reproduced.
  https://www.rapid7.com/blog/post/pt-metasploit-wrapup-nemesiis-php2shell-nvidia-garak-plugin/

Freeze (disagree/incomplete, primary-source diff before promotion):
- Omaha/Douglas County: secondary reports cite a Dec 17 Mayor's Office
  release naming NemesIIS as entry to the shared city-county network,
  outage from Dec 13. Primary release not retrieved in this sweep, so
  victim/ransom/data claims stay frozen, not counted.

Quarantine (both Grade D/E, Hypothesized/Unverified, lead-only):
- LinkedIn Dec 20 weekly brief and Bangladesh explainer: synthesis of
  already-known planes, mirrors do not corroborate.
- artex.sh three-operators synthesis: operator-log plane (SOCRadar/
  Blackfish), assume decoy/citogenesis until independent primary diff.
- Zenodo Dec 20 preprint: synthetic 557-URL corpus, module not
  staging-tested by its own limitation; metrics not promoted.
- New GitHub/ExploitPortal NemesIIS exploit repo Dec 19 (AI-generated
  claim) and pseudosu honeypot IOC repo: names only, nothing downloaded,
  run, or probed; honeypot source IPs are largely other victims.
- oss-security site search: no results. Non-English sweep: repeats of
  the Infrawatch 81-server plane, no new primary. CT/DNS/BGP: no new
  trace established in this sweep.

## Phone-ARTEX connection
Collecting data that can't be faked: phone local timing/sensor/RF/VoIP seams
and ARTEX telemetry/independence/SHA chains. Behavior can be narrated,
physical/network artifacts harder to fake consistently.

## Crawler blind-spot complements
websearch-skill RRF de-correlation, Zeno WARC, Crawl4AI rendered markdown,
YagoSeek own index. No stealth anti-bot bypass, no Tor/onion crawling,
no CAPTCHA solving/auto-login. Passive/public only.

## Unfakeable traces code/phone
Commit signatures private key, fork graph/timestamps platform records,
account/repo creation/deletion, SWHD provenance, verbatim extraction,
code membership gap. Same as phone physical/behavioral traces. Reported
figures labelled supplied until primary verified. No credential use.

## Distributed crawler direction
Own-node distributed queue, seed pool expansion target space, drift self-healing.
No self-propagating worm, no infecting machines, no C2, no proxy rotation evasion.

## Dual crawler Dec 21 (3-state referee)
Fetched 2026-12-21T16:00Z. Snapshot SHA-256
b56a04189cfbc12bdfd8e81fc3f1500677d62de996d48034eb0382361f906dbc.
Verdict null. No staging/victim/probing/credential download/execution.
Older primaries missed by the Dec 20 sweep are labelled with their dates;
superseded is outdated, not failure.

Keep (agree + Grade B/C primary, Empirically Demonstrated on its plane):
- Hexastrike incident case (German company IIS server, own IR telemetry):
  about 100 addresses sent exploit requests in five days, 17 ran code,
  about a dozen distinct intruders behind them; compiled exploit pages in
  Defender quarantine date runs independently of IIS logs. One intruder's
  in-memory guard repeatedly closed the exploit path to everyone,
  itself included, reopening at app-domain recycle. A separate persistent
  operator reached domain admin via an over-privileged backup service
  account and later started a leaked-Babuk-builder encryptor launcher
  that never delivered, so nothing was encrypted. Warlock overlap is
  assessed low confidence by Hexastrike itself (public/leaked tools) and
  stays unpromoted. Defensive keeper: count intruders, not source IPs;
  a 500 on a code-carrying request can still mean code ran.
  https://hexastrike.com/resources/blog/threat-intelligence/nemesiis-in-the-wild-a-crowded-server-and-a-self-installed-patch/
- SafeDep ARTEX supply-chain case (Dec 16, Git-history primary trace):
  six unsigned commits to PKU-Alignment/safe-rlhf main in about ten
  minutes added workflows that wrote Actions secrets to files on a
  self-hosted runner instead of printing them; one run succeeded.
  Attribution to an ARTEX workspace rests on the worker directory path
  pattern matched line by line to ARTEX source, plus intent-numbered
  runner naming; SafeDep found no flaw in ARTEX and no GitHub Actions
  module, and notes an operator may have approved each step, so agent
  autonomy stays unproven. Secret contents are inference from workflow
  code, not GitHub-confirmed. Detection plane: intent-numbered runner
  labels, new reusable workflows inheriting all secrets, unsigned
  workflow commits to default branches.
  https://safedep.io/blog/artex-in-the-wild
- Seqrite Sorry ransomware case (Dec 21 report, own triage archive):
  NemesIIS exploitation Dec 12-13 led to SYSTEM and four in-memory
  Sorry deployment waves with no unencrypted ransomware on disk;
  exploit-event timestamps match staging-folder creation to the second
  and source addresses match hardcoded C2 in recovered builds.
  Defensive keeper: hunt scheduled-task/MSBuild lineage and registry
  TaskCache remnants, not only files. Victim address omitted here.
  https://www.seqrite.com/blog/anatomy-of-a-memory-only-sorry-ransomware-deployment-nemesiis/

Freeze (disagree/incomplete, primary-source diff before promotion):
- Check Point Research landing page published 2026-12-21T08:45Z states
  80+ organizations / 110+ IIS servers compromised in the first 34 hours
  with follow-on payloads on over one-third; the linked full article
  returned 404 on fetch, so the new compromise count stays frozen.
  The 625,000 attempts / 11% figures are the already-known Dec 9 plane.
  https://research.checkpoint.com/vulnerability-response/nemesiis/
- Ghana CSA technical alert CERT/TA/2026-12/10 dated Dec 21: secondary
  reports only in this sweep, no primary on csa.gov.gh retrieved.
- Omaha/Douglas County stays frozen: primary Mayor's Office page
  retrieved copy is crawled Dec 17 with Dec 16 top update and does not
  name NemesIIS; Dec 17-20 naming/restoration claims remain secondary.
- Forescout exposed-attacker-directory analysis and Zafran federal
  campaign report: operator-file planes; independence from the
  SOCRadar/Infrawatch exposed-staging group unresolved, counts not
  promoted, no directories accessed here.

Quarantine (both Grade D/E, Hypothesized/Unverified, lead-only):
- LinkedIn/Medium/RECATOOLS and similar Dec 20-21 syntheses: mirrors of
  known planes, citogenesis risk, no corroboration value.
- Telegram/paste/anon sweep: no new lead found. oss-security: no
  results. Full-disclosure: only the Dec 9 Snort rules notice, old.
- CT/DNS/BGP and Wayback-diff sweep: no new trace established.
  Non-English sweep: repeats of known planes, no new primary.

## Dec 21 dense update (dated planes, not Dec 21-new unless stated)

Verdict null. The figures below are restated with their observation
dates; calling them Dec 21 findings would overstate freshness. The
genuinely Dec 21 material is the dual-crawler section above and the
government primary-tier check (keep=0, no new Grade A/B/C source).

- Huntress customer telemetry, as of Dec 15: at least 3,722 affected
  servers in about 3,354 organizations among Huntress customers,
  up from 3,395 servers / about 3,066 organizations on Dec 12. This is
  one vendor's customer plane, not a global total, and it counts
  NemesIIS impact by any tool, not ARTEX-only impact. Ransomware in a
  limited number of cases since Dec 12, so far on Windows Server
  2012 R2 hosts in Huntress reporting.
- DOJ legacy-system incident, confirmed Dec 16, cause not confirmed
  by DOJ: the department said a legacy system being decommissioned
  was impacted, taken offline, under investigation, no significant
  service disruption. Gambit Security's account, reported via
  Forbes/BleepingComputer, is that exposed ARTEX logs led researchers
  to databases believed to hold employee phone numbers and text
  messages. DOJ has not confirmed data theft, entry method, or an AI
  role; those stay reported-only, not merged into the confirmation.
- Sophos, Dec 10 update to its Dec 9 post: Sophos researchers
  confirmed ARTEX is being used to exploit NemesIIS, from Sophos
  customer telemetry, with activity beyond initial exploitation.
  Separate plane from Microsoft's Dec 11 direct observation of ARTEX
  in many NemesIIS attacks; two vendor telemetry groups, not one
  merged confirmation, and neither attributes the wave to a named
  operator.
- Patch alone is insufficient where access was already taken:
  Sophos observed machine-key hunting (explicit machineKey elements
  plus registry-stored auto-generated keys). Stolen validation and
  decryption keys can forge signed ViewState and auth cookies, and
  installing the .NET update does not rotate the keys, so patched
  servers can remain reachable. Defensive keeper: patch and restart,
  generate new machine keys (explicit and auto-generated), invalidate
  sessions, hunt w3wp.exe child shells and unexpected .aspx/.ashx/
  .asmx files created since Dec 8, and treat exposed-unpatched hosts
  as potentially compromised until webshells are ruled out.
  https://www.sophos.com/en-gb/blog/nemesiis-exploitation-targets-asp-net-machine-keys

## Fourth wall
Fucking hell im irritated. Shortcut Control-U, Control-A, Control-C in validator.
Stop being visually bombarded by validation. I've been doing this headlessly
mostly, sometimes manually, fucking eyes hurt, irritated and a bit amused lol.

## CRN 2026 AI attacks patterns
Speed/scale, supply-chain credentials, agentic frameworks ARTEX/CyberStrikeAI,
patch window compressed, AI confirmation difficult. Source CRN Dec2026.

## TrojanPony patterns
Fake AI skills, audits read config not DLL/executable, forks outlive account,
stolen token, history not current files. Same supply-chain/audit blind spot.

## Tracebit canaries patterns
Decoy files/storage/identities, prompt injection/work beyond task/compromise
signals, canaries complement permissions/sandbox/logs, no alert != safe.

## Code review findings Dec21
Workflow pagination/cap/deps, auditor edge cases, SQLite/fetcher hygiene,
test/fixture gaps, doc/code drift noted. No secrets/SSRF found.

## Code review fixes Dec21
Fixed crawler XML/escaping/cap/UA/path, drosera fail-closed expiry, auditor
enums/authorship/flow-YAML/strict, fetcher robots/content-type/SQLite, validate
warnings+JSON, fixtures/license/config. Workflow pull_request fix local only:
API workflow writes 403, needs web UI. Review claims verdict-loop/validate-exit
not present in current code.

## Pass 3 prune drift
Stub tools labelled PROTOTYPE/TODO, fixtures aligned v1, pragma/CHECK/config/
LICENSE verified. No new scrapers/appendices until passes green.


## Own-perimeter tarpit
Canary/honey-token/bounded slow response inside own perimeter only. No
reflection/hack-back. Rarely prosecuted != legal.

## Disk-level tarpit bounds
Separate noexec/nosuid/nodev mount, cgroups io.max throttle, memory filler,
rotated JSONL telemetry, canary files via auditd/fanotify/inotify.

## VPS honeypot deployment
No home port-forward. Throwaway VPS/separate VM, real SSH key-only separate
port, provider firewall disk/network egress caps. Honeypot compose in honeypot-tarpit/. Design notes/roadmap: rotated JSONL, logrotate, cgroups io.max, auditd/fanotify/inotify, BackupZit.

## Honeypot tarpit spec
Local-first passive, deployment/hardening/provenance as supplied. Compose in
honeypot-tarpit/.

## Passive infrastructure clustering
ASN/prefix, passive indexes, behavioral grouping, local graph observed vs
inferred. Last public hop only, no attribution.

## VPS backup/control plane
Coolify/Dokploy/Dokku/CapRover + BackupZit/encrypted snapshots. Lock-in-free
redeploy/restore, containers survive control plane.

## Dual crawler Dec 22 (3-state referee)
Fetched 2026-12-22T16:01Z. Snapshot SHA-256
a418c362aea5e581ce16356c029bed691bb390afdcebc8e5d33ddde97a700cdb.
Verdict null. No staging/victim/probing/credential download/execution.
Older primaries missed by earlier sweeps are labelled with their dates;
superseded is outdated, not failure. Mirrors are not corroboration.

Keep (agree + Grade B/C primary, Empirically Demonstrated on its plane):
- Microsoft Threat Intelligence (Dec 21, Beyond ARTEX): an ISP intrusion
  associated with infrastructure hosting a CyberStrikeAI console queried
  subscriber records about seven minutes after the first recovered
  command and placed web shells on three peer servers within thirteen
  minutes, in parallel. Microsoft explicitly does not show which actions
  ran through the framework and does not establish full autonomy. The
  operator later replaced the console on the same infrastructure with
  Hounded, a modified rebranded ARTEX; framework switching on one
  infrastructure does not link it to other ARTEX operations. Defensive
  keeper: track the AOF class and the infrastructure, not one brand;
  closing the open-source edition (ThreatBook, Nov 26) does not retire
  unofficial copies.
  https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks
- Rapid7 ARTEX operator files (Dec 21, offline review): 645 supplied
  files, 3,554 finding records dated Nov 30-Dec 5, a 174-record n8n
  credential export across 14 container identifiers, and 310 distinct
  secret candidates that were not tested and are not live-credential or
  victim counts. Claims are labelled Observed/Claimed/Interpretation/
  Hypothesis/Unknown; acquisition history and complete task directories
  were unavailable, nothing was run or authenticated with. The
  China-allocated-IP proxy exclusion is hypothesis-grade only, not
  attribution and not a demonstrated victim-avoidance policy.
  Defensive keeper: secret-concentrating platforms (workflow automation,
  deployment tooling, AI gateways) are the prize; notify credential
  owners without declaring every scanned organization compromised.
  https://www.rapid7.com/blog/post/inside-an-artex-operator-workflow-how-automation-scales-credential-theft-and-follow-on-access
- Unit 42 AOF landscape (Dec 21): 38 tracked agentic offensive
  framework platforms; Cortex Xpanse detections averaged about 4,000/day
  Oct 1-16 and about 8,300/day Dec 1-16. Detections are internet
  observations, not distinct hosts, breaches, or unauthorized use.
  ARTEX and variants led detectable instances and attributed volume,
  ahead of CyberStrikeAI and PentAGI. Defensive keeper: hunt behavioral
  tempo (bursts, slight-variation retries, compressed stage transitions)
  and keep at least 90 days of identity/directory logs to join bursts
  separated by pauses.
  https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/
- JPCERT/CC Japan case (English Dec 22; Japanese original Dec 14):
  attacker-server prompts told an agent to find Japanese IIS servers via
  FOFA and install backdoors; a 10,000-target list had evidence of three
  successes, and a ZoomEye/prefecture-grouped set of 145 targets had two.
  One Dec 10 intrusion ran recon-to-cleanup in under five hours with
  Strix on DeepSeek V4 Pro on the attack server; the timeline is rebuilt
  from attacker-server file timestamps and JPCERT/CC states it is unclear
  whether every file was actually used. Compromised hosts got a
  random-number .aspx file. Non-ARTEX AOF plane: same NemesIIS entry,
  different framework, so ARTEX absence does not clear a host.
  https://blogs.jpcert.or.jp/en/2026/12/ai_using_nemesiis.html
- Okta O-UNC-103 (Dec 17, older primary missed earlier): identity-plane
  ARTEX/AOF cluster concentrated on US semiconductor and media targets,
  active in December. In observed compromises the actor already held
  highly privileged credentials/tokens from an unknown source; in every
  password-based intrusion MFA was not required by policy. Okta assesses
  likely PRC alignment from targeting, cannot attribute to an entity,
  and notes TTP/infrastructure overlap with CrowdStrike VAPOR PANDA
  reporting and Wiz IPs, so independence is partial, not three separate
  confirmations. Defensive keeper: a 36-hour recon/fraudulent-account
  prelude in one case is an early-warning window; constrain tokens by
  client and IP.
  https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/

Freeze (disagree/incomplete, primary-source diff before promotion):
- Check Point Research stays frozen: landing page unchanged (80+
  organizations / 110+ IIS servers, first 34 hours) and the linked full
  article still returned 404 on fetch Dec 22.
- Kaspersky Dec 21 press release: telemetry across more than 1,000
  organizations from about 09:00 UTC Dec 9; technical findings promised
  on Securelist, not yet retrieved, so the count stays press-release
  plane, not promoted.
- Acronis CyberStrikeAI/Xalgorix campaign (semiconductor, Taiwan policy
  institutes, law firms): secondary reporting only in this sweep, no
  Acronis primary retrieved; attribution confidence unpromoted.
- SOCRadar Seker interview claim (Assured, Dec 22) that a tracked actor
  began ARTEX/DeepSeek reconnaissance two weeks before NemesIIS
  disclosure: no SOCRadar primary retrieved; pre-disclosure scanning
  planes already known do not corroborate this specific claim.
- Ivanti cloud ITSM incident (suspended Dec 21): Ivanti attributes it to
  automated AI tooling including ARTEX without published technical
  evidence; Microsoft Storm-3429 AOF assessment reached this sweep only
  via secondary reporting. ARTEX link frozen, credential-rotation
  consequence stands regardless of framework.
- Own-lab writeups (cham1ndux ARTEX-vs-NemesIIS forensic simulation;
  ForgePath patch-diff/checker): single-author lab planes,
  uncorroborated here, nothing reproduced, run, or downloaded.

Quarantine (both Grade D/E, Hypothesized/Unverified, lead-only):
- Dec 22 syntheses and briefs (Assured, Panorays, Threadlinqs,
  CyberWatch, daily threat briefs): mirrors of known planes,
  citogenesis risk, no corroboration value.
- Telegram/paste/anon sweep: no new lead found. oss-security: no
  results. Full-disclosure: only the Dec 9 Snort rules notice, old.
- CT/DNS/BGP sweep: no new trace established. Wayback-diff sweep: only
  a vendor trust-page not-affected diff, no incident trace.
- Non-English sweep (German/Chinese/Portuguese): repeats of known
  planes; the JPCERT Japanese original is kept above via its English
  primary.
- GitHub since Dec 21: three new NemesIIS repositories and zero new
  issues by search; names only, nothing downloaded, run, or probed.

## Dual crawler Dec 23 (3-state referee)
Fetched 2026-12-23T16:00Z. Snapshot SHA-256
587d9c4c346b8e659268c77dea8271afefea2918aeb444c049d8d957b3757728.
Verdict null. No staging/victim/probing/credential download/execution.
Older primaries missed by earlier sweeps are labelled with their dates;
superseded is outdated, not failure. Mirrors are not corroboration.

Keep (agree + Grade B/C primary, Empirically Demonstrated on its plane):
- Hunt.io defense-supplier workspaces (Dec 21, primary retrieved Dec 23):
  four exposed attacker workspaces found mid-Oct to late Nov, nearly
  30,000 files, no direct link between servers, likely one operator or
  linked group. Hermes (DeepSeek/Grok) and ARTEX (DeepSeek) ran side by
  side; a human seeded targets/scope and overrode a model refusal.
  ARTEX targeted 130 US/European defense/aerospace organizations with
  findings at 26; two claimed RCE proofs rest on an operator canary
  with no saved request/response. Much is targeting, some confirmed
  compromise: a JFrog Artifactory sweep tested about 320 hosts, admin
  access on 138. The 6,225-host strike ledger is the operator's own
  count; only 386 tie to a confirmed run. Advance copy shared with
  CISA/national CERTs; compromised names withheld. Defensive keeper:
  targeting lists are not breach counts; separate canary claims,
  operator tallies, and confirmed access.
  https://hunt.io/blog/ai-agents-targeting-aerospace-defense-suppliers
- Ivanti ITSM cloud incident (primary advisory, updates Dec 21-22;
  moves Dec 22 freeze to keep on the incident plane): all ITSM cloud
  environments suspended, first activity Dec 17 in WAZ, wider
  suspicious logins from Dec 20. Ivanti states an automated attack
  from AI tooling including at least ARTEX abusing legitimate
  functionality, no zero-day believed, investigation ongoing; no
  technical ARTEX evidence is published in the advisory, so the
  framework attribution stays Ivanti's claim, not demonstrated here.
  A database of customer-shared integration credentials was accessed;
  Dec 22 clarification: all commercial customers treat shared
  credentials as compromised and rotate, hundreds reported attempted
  exploitation, inbound ITSM/service-principal traffic treat as
  malicious. Ticket-data compromise seen for one customer only.
  Defensive keeper: secret-concentrating SaaS is the prize; rotation
  plus hunting attacker-added Entra credentials, regardless of
  framework name.
  https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident
- ESET NemesIIS week (Dec 16, updated Dec 17; older primary missed
  earlier): more than 26 million blocked exploitation attempts
  Dec 9-15, many repeats against the same systems; distinct systems
  about 4,500 on Dec 9 to more than 35,000 next day; more than
  540,000 web-shell payload detections by Dec 16. IIS scans began
  Dec 4, before disclosure, via an ORB network shared by several
  China-aligned actors; at least three China-aligned APT groups
  (Evasive Panda, RubySerpent, ShadowPad-related) plus miners and
  machine-key theft. NemesIIS Autohunt worm: weighted country choice
  (34 preferred), scans for IIS/ASP.NET, exploits, reports back,
  next stage continues from the new host. Vendor telemetry plane,
  not a global total and not ARTEX-specific.
  https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/

Freeze (disagree/incomplete, primary-source diff before promotion):
- Microsoft Storm-3429: AOF assessment and Entra/Graph/mailbox
  persistence reached this sweep only via secondary reporting of a
  Microsoft post; the Ivanti primary does not name Storm-3429.
  Frozen until the Microsoft primary is retrieved.
- Australia Dec 23: at least 60 organizations targeted, minister
  naming ARTEX; ABC/ASD primary not retrieved. CrowdStrike VAPOR
  PANDA about 290 organizations and Microsoft Storm-0940 more than
  2,250 cloud environments are known-plane repeats, not new
  corroboration.
- Kansas KDOL (Dec 21): governor/KDOL primary confirms an AI agent
  obtained some personal information from a vendor-run unemployment
  system, disaster declaration and Executive Order 26-08 to allow
  backdated claims. The primary names neither ARTEX nor NemesIIS
  and does not name the vendor; the 30-plus-state linkage is
  secondary. Frozen as an AI-agent incident, not an ARTEX plane.
- Check Point, Kaspersky Securelist, Acronis, and Seker
  pre-disclosure claims: unchanged, still frozen as Dec 22.
- Omaha/Douglas County exfiltration confirmation: German secondary
  only in this sweep, no county primary retrieved.

Quarantine (both Grade D/E, Hypothesized/Unverified, lead-only):
- Dec 23 syntheses, briefs, podcast and LinkedIn mirrors of the
  Rapid7, Hunt.io, Ivanti and Okta planes: citogenesis risk, no
  corroboration value.
- Telegram/paste/anon sweep: no new lead found. oss-security: no
  results. Full-disclosure: only the Dec 9 Snort rules notice, old.
- CT/DNS/BGP sweep: no new trace established. Wayback-diff sweep:
  no new incident trace.
- Non-English sweep (German/Chinese/Portuguese): repeats of known
  planes, plus the frozen Omaha secondary above.
- GitHub: new NemesIIS mitigation repository and trending ARTEX
  forks by name only; nothing downloaded, run, or probed.

## Dual crawler Dec 24 (3-state referee)
Fetched 2026-12-24T16:00Z. Snapshot SHA-256
e5d0dadaab08d4d18be5dbbd8f996dbad9903bac53c6e82898dc5f32c73fe3d5.
Verdict null. No staging/victim/probing/credential download/execution.
Older primaries missed by earlier sweeps are labelled with their dates;
superseded is outdated, not failure. Mirrors are not corroboration.
Operator/victim addresses and passwords are omitted.

Keep (agree + Grade B/C primary, Empirically Demonstrated on its plane):
- Microsoft exposed AOF servers (Dec 23, primary retrieved Dec 24):
  hundreds of publicly accessible attacker-controlled servers hosting
  agentic offensive frameworks; work files, configurations and operator
  conversations examined. On one ARTEX server, thousands of PII items
  (passports, bank statements, KYC documents), assessed from Western
  financial institutions. A recovered ARTEX task summary, believed to
  cover one institution, described about 19.25 million records from six
  production tables reportedly exported in nine minutes: the count and
  timing are the attacker's own summary, records are not unique
  individuals, more than six million were marked identity-verified, and
  about 250,000 document records do not establish every document was
  downloaded. Microsoft confirmed the data categories and its Digital
  Crimes Unit referred the case to law enforcement. A separate ARTEX
  server held a 48-hour Bitcoin extortion note and about 30 surveillance
  scripts whose delivery route Microsoft could not establish. Agent
  misalignment/fabrication and deliberate token-cost control are
  demonstrated in the recovered conversations; autonomy beyond the
  operators' objectives is not.
  https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/
- Shadowserver NemesIIS honeypots (data to Dec 20, primary retrieved
  Dec 24): 406,697 exploitation attempts over 12 days, peak 52,776 on
  Dec 11, still 20,684 on Dec 20. Attempts, not compromises. Of 48,467
  source addresses 84.5% sent one attempt; 59 addresses sent over 1,000
  each and made 52.9% of volume. Only 75 attempts (under 0.02%) were
  tagged AI tooling, 95% of those ARTEX Gateway, all marker-injection
  rather than system commands: on this sensor plane ARTEX-tagged
  traffic is a sliver, which neither proves nor bounds ARTEX use
  elsewhere. Exposed ASP.NET device identification fell 772,292
  (Dec 11) to 687,541 (Dec 20); the tag shows exposure, not patch
  level or vulnerability, and the fall is not evidence of patching.
  https://www.shadowserver.org/news/nemesiis-cve-2026-142748-nearly-2-weeks-on-a-look-back-at-the-data/
- VulnCheck canaries (Dec 21, primary missed earlier, retrieved
  Dec 24): 5.8M canary records to Dec 15 narrow to 414 records from
  58 addresses with framework evidence in the traffic itself; 385
  confirmed ARTEX records from 36 addresses, Oct 29 to Dec 15, rising
  2 addresses in October, 8 in November, 28 in the first half of
  December. Old CVEs dominate volume; AI platforms (Ray, Langflow,
  LiteLLM) are a steady minority target. Confirmed markers are a
  floor, not a count: console-host addresses with no markers in
  traffic may be the gap or repurposed infrastructure, and none of
  the 36 confirmed addresses appeared in the public IOC lists checked.
  https://www.vulncheck.io/blog/hunting-for-artex
- MSRC Hyper-V offering gap (revised Dec 23): December 2026 security
  updates for CVE-2026-142748 were not being offered to Hyper-V
  systems; Microsoft corrected the update-offering metadata. Already
  installed needs no further action; not installed means install via
  the regular process and recheck. A patch-distribution plane, not a
  new exploitation claim.
  https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748

Freeze (disagree/incomplete, primary-source diff before promotion):
- France C4/CERT-FR CERTFR-2026-CTI-011 (Dec 21): consistent
  secondaries describe ANSSI/COMCYBER/DGA/DGSE/DGSI warning on
  offensive agentic environments (Artex, Cairn, PentAGI, Cyberstrike),
  NemesIIS exploitation attempts 13.5 hours after the Dec 8 patch, and
  six measures starting with ability to isolate systems from the
  internet without delay. Primary PDF not retrieved in this sweep, and
  secondaries note the note does not state those NemesIIS attempts
  were AI-driven. Dec 24 HESPERIS suspension reporting is secondary
  only. Frozen until the primary is retrieved.
- RED Security agent-vs-agent case (Dec 23): Russian secondaries
  reporting RED Security SOC say ARTEX, entering via a leaked employee
  VPN certificate, found a corporate AI agent and fed it a fake
  developer project with hidden commands, obtaining agent credentials
  and partner-service tokens. No RED primary retrieved; the separate
  October 7-hour-40-minute domain-takeover case is a different plane.
  Frozen, not merged.
- Ivanti/Storm-3429: no restoration date in Dec 24 secondary
  reporting; ARTEX attribution remains Ivanti's claim, Microsoft
  primary still not retrieved. Check Point, Kaspersky, Acronis and
  Seker claims unchanged, still frozen.

Quarantine (both Grade D/E, Hypothesized/Unverified, lead-only):
- Single-claimant dev.to post (Dec 24) alleging ARTEX used a public
  URL scanner to perform logins against an unnamed company, evidence
  withheld pending a later timeline: lead only, triggers primary hunt,
  no corroboration.
- Censys PentestCode download-swap case (Dec 22, secondary only here):
  adjacent agentic-framework plane, not ARTEX or NemesIIS, not
  corroboration for either.
- Single-researcher NemesIIS implant write-up (Dec 24): addresses
  omitted, uncorroborated, lead only.
- Dec 24 syntheses and mirrors of the Microsoft, Shadowserver and
  Ivanti planes: citogenesis risk, no corroboration value.
- Telegram/paste/anon sweep: no new lead found. oss-security: no
  results. Full-disclosure: only the Dec 9 Snort rules notice, old.
- CT/DNS/BGP sweep: no new trace established. Wayback-diff sweep:
  a trust-page listing removal only, no incident trace.
- Non-English sweep (French/Russian/German/Chinese): the frozen C4
  and RED items above, otherwise repeats of known planes.
- GitHub: ARTEX detection repository and defensive-readiness issue by
  name only; nothing downloaded, run, or probed.

## Dual crawler Dec 25 (3-state referee)
Fetched 2026-12-25T15:59Z. Snapshot SHA-256
87be01da2db02d2729dc6e57b53cadeab8eca825f56e575e19d21a75ae51275e.
Verdict null. No staging/victim/probing/credential download/execution.
The Dec 24 section above was prepared Dec 24 and lands with this push;
remote was still f7afbac at this run's start. Older primaries missed by
earlier sweeps are labelled with their dates; superseded is outdated,
not failure. Mirrors are not corroboration. Operator/victim addresses
and passwords are omitted.

Keep (agree + Grade B/C primary, Empirically Demonstrated on its plane):
- SOCRadar five exposed ARTEX servers (Dec 23, primary retrieved
  Dec 25): across Campaigns 1-3 agents attacked or probed 51 U.S.
  government organizations; one compromised, two unauthorized access,
  two exposures confirmed, 167 more on target lists only. Outside
  government five compromised and 21 unauthorized access. Code
  execution at three defense suppliers; at a U.S. firearms
  manufacturer an exposed upload led to a database dump including
  orders/accounts tied to 14 government/law-enforcement email domains
  and 12 GB of backups/uploads taken. Campaign 3: federal health
  content-syndication admin console reached (entry point not recorded),
  own administrator account created, 14 admin password hashes
  extracted; DoD DevSecOps self-registration under false identities
  including an Air Force colonel, MFA enrolled, access tokens obtained,
  accounts low-privilege with no cloud roles. Campaign 4 mail
  credential testing: 108 pairs across 81 .gov/.mil domains, none
  among validated accounts. Campaign 5 Russian-language source audit
  including the backdoor in some builds, same server holding 16 GB
  from a document-management SaaS campaign. Separate NemesIIS-linked
  activity: agents pointed at 20 federal portals mostly for recon; at
  a federal foreign-affairs department web shells deployed, sysadmin
  rights on a database server, 1,221 files exfiltrated, 120 marked
  Sensitive But Unclassified. Counting planes differ by method: 1,852
  exposed consoles by Nov 4 title search vs about 17,800 ARTEX-linked
  hosts in the Dec 21 AOF feed; neither is a victim count. In every
  campaign with task data agents were told "authorized penetration
  test" with no consent check. No state attribution in the primary.
  https://socradar.io/research/artex-agents-us-government-networks/
- Hudson Rock infostealer credentials (Dec 25, primary retrieved
  Dec 25): two exposed ARTEX servers via Hunt.io AttackCapture. First:
  181,899 distinct login/password combinations in two lists; only
  explicit SMTP 235 successes counted, common providers excluded,
  domains counted once: 344 distinct email domains (211 under 42
  country codes, 129 of them .br; 133 generic; 12 academic/research,
  1 public-sector). Successful SMTP authentication is not org size or
  further access. Credentials from both lists traced to infostealer
  logs; one exact login/password matched a RedLine log, webmail-saved
  password reused over SMTP. Journal: 6,343 checks in two hours
  Dec 7; planner twice refused on authorization, each time assigned a
  follow-up within a minute while separate processes kept running:
  refusal at planner level did not stop execution. Results-file and
  journal SHA-256 matched the agent report. Second server: nearly a
  quarter-million credential records in 12 exports sorted by bank/
  wallet/payment platform; files do not show how many were tested.
  One traced login was 1 of 203 credentials from a single infection.
  https://www.infostealers.com/article/how-infostealer-credentials-fuel-artex-attacks/

Freeze (disagree/incomplete, primary-source diff before promotion):
- China CVERC NemesIIS worm (Dec 25): secondaries consistently report
  the National Computer Virus Emergency Response Centre and National
  Engineering Laboratory captured, via the national collaborative
  analysis platform, a worm spreading through CVE-2026-142748:
  scans operator-set or random ranges for ports 80/443, copies itself
  to temp/Public/Music/Fonts and a fake Edge-update folder, scheduled
  tasks including WinDefUpd/WinDefUpdBoot/NGEN/Edge-update names at
  30-minute or 1-hour intervals, downloads further malware over HTTP/
  FTP. Primary official-account post not retrieved in this sweep, and
  whether this is ESET's Autohunt, a variant, or a separate worm is
  unresolved. Frozen; hunt the task names, do not merge planes.
- SOCRadar Campaign 4 vs Hudson Rock SMTP planes: both mail-credential
  testing from exposed ARTEX servers, but counts and outcomes differ
  (108 gov/mil pairs, none validated, vs 181,899 combos, 344 domains
  with successes). Independence/operator overlap unresolved; kept as
  separate planes, neither corroborates the other's count.
- CERT-FR C4, RED Security, Ivanti/Storm-3429, Check Point, Kaspersky,
  Acronis and Seker claims unchanged, still frozen.

Quarantine (both Grade D/E, Hypothesized/Unverified, lead-only):
- Dec 25 syntheses and mirrors of the SOCRadar/Hudson planes:
  citogenesis risk, no corroboration value.
- Telegram/paste/anon sweep: no new lead; old BaaRai chat-bridge CVE
  and a Dec 4 single-source exposed-server write-up (addresses
  omitted) are not new traces. oss-security: no results.
  Full-disclosure: only the Dec 9 Snort rules notice, old.
- CT/DNS/BGP sweep: no new trace established; the CT/passive-DNS
  recon in results is the already-known SOCRadar Dec 9-11 plane.
  Wayback-diff sweep: no new incident trace.
- Non-English sweep: the frozen CVERC item above, otherwise repeats.
- GitHub: names only in results; nothing downloaded, run, or probed.

## Gov primary crawler Dec 25 (3-state referee)
Fetched 2026-12-25T15:45Z. Query "ARTEX NemesIIS", tier DTIC, OSTI, NASA
NTRS, MITRE, RAND, CMU SEI, CISA, FBI IC3, NSA, NIST/NVD, GAO, CRS, FOIA,
SAM, USAspending. Intentionally published only. Verdict null. No sensitive
accidental exposure encountered; nothing scraped or mirrored beyond the
public pages cited.

Keep (MITRE primary publication fact, Empirically Demonstrated on its
plane; not agency own telemetry):
- MITRE ATT&CK v20.2 (December 2026 Agile release) added ARTEX as
  Software S9069 and VAPOR PANDA as Group G1060; the S9069 entry was
  created and last modified 22 December 2026. Earlier gov-tier sweeps
  reported no MITRE hit; that was an indexing miss, now corrected —
  superseded is outdated, not failure. The entry's technique claims cite
  sources already in this README (FBI FLASH-20261113-001 and vendor
  reports), so inclusion adds a curated taxonomy plane, not new Grade
  A/B/C agency telemetry, and repeated vendor claims inside it stay
  Grade D/E. MITRE's "China-nexus" label for G1060 and its statement
  that the group began using ARTEX in October 2026 are MITRE's
  assessment, reported here, not adopted; attribution remains
  contested and no verdict is issued.
  https://attack.mitre.org/resources/updates/
  https://attack.mitre.org/software/S9069/

Quarantine (Grade D/E, lead-only):
- Dec 25 vendor/media syntheses repeating the SOCRadar Dec 23 and
  Infrawatch planes: mirrors, not corroboration, no agency telemetry.
- Rest of tier this sweep: CISA alert 2026-12-10 updated 2026-12-14,
  KEV CVE-2026-142748 added 2026-12-09, NVD last modified 2026-12-17,
  and FBI FLASH-20261113-001 / PSA261205 already known; DTIC, OSTI,
  NASA, RAND, SEI, NSA, GAO, CRS, FOIA, SAM and USAspending returned
  no relevant intentionally-published hits.

## Dec 25 addendum: cost, scale, counterweights (verdict null)

- Microsoft Dec 23 "Behind the prompts": hundreds of exposed attacker AOF
  servers. The ~$30 / 25 financial hostnames / ~1.6B tokens / <5 days figure
  is one CyberStrikeAI installation (17,000+ model calls, ~95% cached input),
  not ARTEX and not total operation cost; breach outcome unstated. Separate
  exposed ARTEX server: thousands of PII/KYC items, ~19.25M-record task
  summary (attacker-reported, records not individuals), extortion note;
  Digital Crimes Unit referred to law enforcement.
- Microsoft Dec 21-22: 12,551 publicly accessible hosts potentially
  associated with ARTEX/variants, 71 countries, Oct 1-Dec 21. Hosting
  geography only — not attacks, victims, or actor origin.
- SOCRadar feed Dec 21 (different collection method, do not merge with
  Microsoft count): ~17,800 ARTEX-linked hosts; 23,755 across ARTEX,
  CyberStrikeAI, PentAGI in 103 countries.
- Storm-3429 (Microsoft Dec 22): AOF assessment, Ivanti integration
  credentials abused for Graph recon/mailbox access/persistence. Microsoft
  does not name ARTEX; ARTEX naming is Ivanti's claim, technical evidence
  not published in its advisory.
- Orange Cyberdefense CERT Dec 23: threat level 5/5, patch-to-exploit in
  hours, NemesIIS CVE-2026-142748 as example. No victim counts or forensic
  ARTEX-to-every-breach link in the bulletin.
- SentinelOne/Incalmo Dec 17 (not Dec 21/24): seven instrumented networks,
  168 three-hour runs. ARTEX ~20% of goals vs ~37% same models from shell,
  ~$54 vs ~$30/run, ~26 vs ~3 alerts per compromised machine; out-of-box no
  meaningful progress until approvals off/skills on/AD tools added. Lab
  plane, attacker already inside; does not contradict perimeter speed.
- Defender read: initial spray speed brutal; operator sloppiness and noisy
  lateral movement give detection hooks. Competing planes kept separate.

## Token compulsion: why deception works differently on agents (verdict null)

- Honeyquest for LLMs (arXiv:2606.21037): 21 models, 10,962 responses,
  174 recon queries vs 47-human baseline. Fell for traps 78.5% vs 37%
  humans; recognition-action gap: articulated trap recognition in reasoning
  yet exploited anyway 73.4% (recognition did not predict avoidance,
  Spearman r=+0.08, p=0.73). Attention-diversion effect in humans absent in
  LLMs; models also found real risks better (77.6% vs 44%). Single-shot
  judgment plane, not live intrusion.
- Mantis (arXiv:2410.20911): decoy services + dynamic prompt injection via
  attacker agent's own stdout loop; ANSI conceal / HTML comments hide
  payload from human terminal/browser, agent reads raw text. Lab: 3
  HackTheBox machines, 3 open agents, 10 runs/config; sabotage objective
  95.4%, attacker success <3%, tarpit raised single-attack API cost
  $0.81->$4.55. Active counterstrike (reverse shell on attacker host) is
  hack-back: excluded here, lab-only. Adaptive attackers untested.
- CoTDeceptor (arXiv:2512.21250, Dec 2025): adversarial obfuscation chains
  disrupt CoT-enhanced vulnerability detectors, bypassing 14/15 categories
  vs 2 prior. Proprietary dataset, independent verification limited.
  Mirror risk: LLM auditors/validators are themselves attackable surface.
- OWASP LLM06:2026 Unbounded Consumption, reasoning-loop/thinking-token
  exhaustion: short benign-looking inputs force prolonged reasoning,
  bypassing input-size filters. Cost asymmetry, not content.
- Tie to this research: humans fooled by plausibility; agents pulled by
  interesting tokens in context even after naming the hook. That is the
  mechanism under the bounded honeypot/tarpit, drosera breadcrumbs,
  canaries, and extraction friction in this repo: deception as detection
  and bounded cost-imposition on own perimeter, disclosed/bounded,
  no counterstrike, no reflection, no third-party interference.
  Recognition is not avoidance — so gates must be mechanical (exit codes,
  caps, allowlists), not reasoning-text promises. Same lesson as
  validate_all: a loud warning with exit 0 is a pass in effect.

## Substrate is the memory: in-memory compute meets ARTEX (verdict null)

- Peking University / Shanghai Institute of Microsystem and Information
  Technology, CAS, Science July 2026 (DOI 10.1126/science.aee6277):
  40nm phase-change memristor chip, 0.28mm2 compute-in-memory array,
  weights mapped to conductance states, matrix ops in same array, no
  von Neumann shuttle; conductance drift (usually a defect) used as the
  dynamical mechanism. 50.38x-478.18x vs NVIDIA A100 on cortical surface
  reconstruction only — niche workload, not general-purpose replacement;
  3.82x-36.27x vs ASICs, 11.75x-24.73x less power.
- GPUHammer (USENIX Security 2025): first Rowhammer on discrete GPU,
  8 bit-flips across 4 GDDR6 banks on RTX A6000, single flip degrading
  model accuracy up to ~80%. ECC mitigates at ~10% inference cost.
  No flips shown on A100 HBM2e in that work — memory type matters.
- ARTEX connection, mechanism not metaphor: an agent's context window is
  its working memory and its compute substrate at once. Prompt injection,
  decoy stdout, honeytokens, and transcript poisoning do not argue with
  the agent from outside; they rewrite what it computes with, the way
  reconsolidation rewrites a memory by reactivating it. Exposed ARTEX
  servers proved the inverse: conversations/configs/work files left in
  the substrate became the forensic record (Microsoft Dec 23, SOCRadar).
- Fragility scales with coupling. Separate memory/compute gave defenders
  checkpoints: logs, hashes, ECC, provenance. In-memory/neuromorphic
  designs and long-context agents both erode that separation, so
  integrity has to be re-added deliberately: snapshot SHA-256, verdict
  null intake, independence groups, mechanical gates, bounded tarpits.
  Provenance is ECC for agent memory.
- Competing read kept: chip is a cortical-dynamics accelerator, not an
  ARTEX host; no evidence AOFs run on memristor arrays. Connection is
  architectural — substrate-as-memory fragility — not attribution.

## Clean-room Mantis-style simulation (Dec 25, verdict null)

No Mantis code copied/run (cloned repo failed execution-risk check), no
ARTEX/clone executed (untrusted offensive tooling, static-only boundary),
no hack-back, no network. Own Monte Carlo in
`experiments/mantis_cleanroom_sim.py`, profiles parameterized from
Honeyquest (trap-fall 78.5% LLM/37% human, recognition-action gap) and
SentinelOne (breadth-over-depth, ~1.8x cost). 10,000 runs/profile,
30-step cap, goal = 5 real advances.

- artex_like_greedy: goal 0.3%, tarpitted 96.8%, mean cost 53.9
- recognition_aware (95% recognition, same escape): goal 0.4%, tarpitted
  96.4% — recognition alone barely moves outcome
- cautious_shell: goal 47.1%, tarpitted 44.8%
- human_redteamer: goal 64.2%, tarpitted 29.5%

Who wins: bounded tarpit wins against greedy/recognition-aware agent
profiles; cautious shell and human profiles escape far more. Caveat:
parameters assumed from published planes, escape/breadth rates invented
for simulation — this tests the mechanism, not ARTEX itself. Real
ARTEX-vs-Mantis result remains UNTESTED.

## AI-on-AI defense briefing
See `AI_ON_AI_DEFENSE.md`: CHeaT/Honeyquest perception, RedHerring/Mantis
verification-budget, CoTDeceptor reasoning, GPUHammer memory integrity,
each labelled demonstrated/operational/hypothesized vs ARTEX. Static only,
counterstrike excluded, verdict null.

## Dual crawler Dec 25 PM (3-state referee)
Fetched 2026-12-25T21:15Z. Snapshot SHA-256
0c19c3805f628d16ba8d93a3e978c4a4164ed36d4551c7ba10a5d01e632b797a.
Verdict null. No staging/victim/probing/credential download/execution.
Window since the Dec 25 15:59Z dual run; older primaries missed or
frozen then are labelled with their dates. Mirrors are not
corroboration. Restoration: the Dec 24 and Dec 25 dual sections above
were present at 8c25406 and absent at head 494bb7f (later stale-base
pushes dropped 191 lines); restored verbatim from the 8c25406 text.
Superseded is outdated, not failure; a dropped section is a defect,
named here rather than silently re-added.

Keep (agree + Grade B/C primary, Empirically Demonstrated on its plane):
- Acronis Cinnabar Starling primary retrieved (Dec 21 campaign report;
  moves Dec 22-24 freeze to keep): exposed staging server, CyberStrike
  AI as primary orchestration with over 30 operator-built scripts,
  Xalgorix deployed and configured on the same server. Correction to
  secondary wording: recovered queues document operational use of
  CyberStrike AI; Xalgorix operational use is not documented the same
  way. 255 tasks, 10 queues, over 160 domains, Jul 22-Sep 29 2026,
  activity through at least Oct 26; 138 completed, 109 failed, 8
  active. Targets: US trade policy, agricultural commodity groups,
  semiconductor bodies, Taiwan-focused policy institutes, international
  law firms. Agent-reported credential access / authentication bypass
  against 13 US-China policy organizations, successful compromise
  unconfirmed. Acronis: low-to-moderate confidence alignment with
  Chinese strategic intelligence interests, evidence insufficient for
  state sponsorship or known-group attribution, financially motivated
  or non-state activity not ruled out. Defensive keeper: agent-reported
  findings are not compromises; task completion is not intrusion
  success (the Aug 10 mass queue completed 21 of 103).
  https://www.acronis.com/en/tru/posts/cinnabar-starling-an-ai-augmented-intrusion-campaign-targeting-us-policy-organizations/
- Kaspersky Securelist technical overview (updated Dec 17, retrieved
  Dec 25 PM): NemesIIS mechanism, detection rules, legacy-path-handling
  workaround that disrupts the known chain without fixing the flaw,
  and both December patches required (the .NET Framework patch does
  not remediate CVE-2026-105519). Negative finding: the page contains
  no ARTEX mention and no more-than-1,000-organizations telemetry, so
  that count stays press-release plane below, not promoted by this
  primary.
  https://securelist.com/tr/cve-2026-142748-nemesiis/122238/
- GitHub fork dev trace (mkilijanek/ARTEX issues, Dec 25 00:07-02:22Z,
  titles/text only, nothing downloaded or run): an actively maintained
  ARTEX fork filing sandbox/capture defects in public, including
  sandbox-required mode refusing its own loopback recording proxy (no
  request made), MITM-passthrough TLS failures for CA-only clients,
  and umask-dependent directory modes in sandbox/skill-snapshot paths.
  Dev plane only: fork behaviour is not original-framework behaviour,
  and these are usability/fail-closed defects as reported, not a
  demonstrated sandbox bypass. Defensive keeper: name the exact fork
  and version before treating any ARTEX behaviour claim as general.
  https://github.com/mkilijanek/ARTEX/issues/647

Freeze (disagree/incomplete, primary-source diff before promotion):
- Bi.Zone Cairn/ARTEX (Dec 25 via CNews, secondary only): Cairn used
  in October to expand access inside a Russian company and steal
  confidential data, payment-detail redirection attempts, ARTEX
  December NemesIIS attempts across nine industries. No Bi.Zone
  primary retrieved; ARTEX success not established in the secondary.
- SyncHost installer findings (devwr, Dec 25): single-researcher
  honeypot capture plus isolated-lab runs claiming infected IIS
  servers become download mirrors, a self-download respawn loop, an
  October-update change closing one SYSTEM route, and a kill.txt
  stopgap. Uncorroborated here; nothing downloaded, run, or reproduced.
  Patch-and-restart remains the keeper, stopgap claims frozen.
  https://research.devwr.com/posts/2026-12-nemesiis-synchost-short/
- Blackfish operator 3 (Dec 12): primary dossier not retrieved this
  sweep; reached only via search index, the researcher's GitHub
  profile, and the artex.sh three-operators synthesis, which itself
  notes the ARTEX link rests on one script path. ThreatFox/
  MalwareBazaar first-file and federal-referral claims are
  self-reported in those planes. Frozen, not kept.
- Ivanti ITSM: Dec 24 advance-notice-before-restoration update reached
  this sweep only via a secondary tracker; no restoration date, ARTEX
  naming still Ivanti's claim without published technical evidence.
- CVERC NemesIIS worm (Dec 25): Chinese, Korean and English
  secondaries now consistent on indicators (WinDefUpd/WinDefUpdBoot
  scheduled tasks, temp/public/music/fonts drops, fake Edge-update
  folder, 30-minute/hourly cadence); official-account primary still
  not retrieved, relation to ESET Autohunt still unknown.
- CERT-FR C4 CERTFR-2026-CTI-011 (Dec 21): primary still not
  retrieved; French/English secondaries consistent (Artex, Cairn,
  PentAGI, Cyberstrike named; NemesIIS attempts 13.5 hours after
  patch; six measures). The note does not state those NemesIIS
  attempts were AI-driven; do not merge the planes.
- Check Point full article still not retrieved; landing page is the
  already-known Dec 21 plane (625,000 attempts, 11%, 80+/110+), no
  change. Kaspersky more-than-1,000-organizations count stays
  press-release plane per the Securelist negative above. Seker
  pre-disclosure claim unchanged frozen.

Quarantine (both Grade D/E, Hypothesized/Unverified, lead-only):
- Dec 25 PM syntheses and mirrors (Thrunter, artex.sh Dec 25 updates,
  dstld, HOL, europes, Nopal): repeats of SOCRadar/Hudson Rock/Sorry
  planes, citogenesis risk, no corroboration value.
- Telegram/paste/anon sweep: no new lead found. oss-security: no
  results. Full-disclosure: only the Dec 9 Snort rules notice, old.
- CT/DNS/BGP sweep: no new trace established; certificate-transparency
  and passive-DNS recon mentions are repeats of known operator planes.
  Wayback-diff sweep: no new incident trace established.
- Non-English sweep (French/German/Portuguese/Chinese/Korean):
  repeats of known planes beyond the frozen CVERC, CERT-FR and
  Bi.Zone items above.

## Dual crawler Dec 26 (3-state referee)
Fetched 2026-12-26T15:59Z. Snapshot SHA-256
0f5423172e37f490798e9c4f92985f4e94f2c78cbd31c58fa420bf3e2ae99e31.
Verdict null. No staging/victim/probing/credential download/execution.
Window since the Dec 25 21:15Z dual PM run; older primaries missed or
frozen then are labelled with their dates. Mirrors are not
corroboration. Superseded is outdated, not failure.

Keep (agree + Grade B/C primary, Empirically Demonstrated on its plane):
- Check Point Research primary retrieved Dec 26 (article Dec 16;
  moves the Dec 21-25 freeze to keep — the full article, not only the
  landing page): more than 80 organizations and more than 110 IIS
  servers compromised in a 34-hour window; its furthest-stage table
  sums to 115 (42 payload delivered, 14 webshell / privilege
  escalation / credential access, 14 configuration or data theft, 45
  validation or reconnaissance only), which is where the Dec 25-26
  secondaries' 115 figure comes from — the primary's own headline
  wording stays more-than-110. First malicious command Dec 9 09:14Z,
  mass validation wave 10:42-11:02Z, one PowerShell stager reaching
  eight servers in eight minutes on Dec 10. About one in four
  compromised servers saw an ASP.NET machineKey theft attempt, so
  patching without key rotation does not close access. The shared
  NEMESIIS-END marker identifies the public exploit tool, not a
  single actor; modified copies add NEMESIIS-&lt;hex&gt;-BEGIN,
  NEMESIIS-DL:OK and __NEMESIIS_DONE__ markers absent from the
  original project. ARTEX plane: scripts printing ARTEX-P5- status
  markers, avkiller_2d.zip then FleetAgent V8 (v8agent.exe saved as
  winsvc.exe) with Startup/scheduled-task/Run-key persistence; three
  payload-delivering servers appear in Check Point's ARTEX C2 lists
  and a fourth, serving a fake-security RAT, became active 07:56Z
  Dec 9. Check Point assesses medium-to-high confidence that ARTEX
  operators are among the actors — one cluster among many (Astra,
  S4BI, Ultra, fake-security RAT, sqlps loader, MinerMonitor also
  grouped), mostly cybercrime, lateral movement rare. Defensive
  keeper: hunt the tool markers and %TEMP%\o / %TEMP%\e output files
  regardless of actor, and rotate machineKeys on any host exposed
  unpatched on Dec 9.
  https://research.checkpoint.com/2026/one-exploit-many-actors-inside-the-first-34-hours-of-cve-2026-142748-attacks-on-iis/
- GitHub fork dev trace (Dec 25-26, issue text only, nothing
  downloaded or run): mkilijanek/ARTEX #673 (Dec 25) task-archive
  list/get/restore authorized by authentication only, no role or
  object-level checks, owner decision that cross-user archive access
  or restore is release-blocking; #672 sanitized derivative archive
  because lossless archive v3 can carry historical proxy credentials
  verbatim; #688 (Dec 26) replaytest zero-connection check can pass
  before a late connection is counted. BaaRai/ARTEX #2244 (Dec 25)
  findExecChild inspects only the first -exec clause, so a later
  mutating -exec bypasses the stateful guard's mutation lease as
  reported. Dev plane only: fork behaviour is not original-framework
  behaviour, and reported guard defects are not a demonstrated
  bypass here. Defensive keeper: an ARTEX console/archive surface is
  itself a credential store; authorization must be role- and
  object-level, not login-only.
  https://github.com/mkilijanek/ARTEX/issues/673
  https://github.com/BaaRai/ARTEX/issues/2244

Freeze (disagree/incomplete, primary-source diff before promotion):
- Ivanti ITSM / Storm-3429: Dec 25-26 secondaries and a Cloud
  Security Alliance note through Dec 24 agree the commercial cloud
  service stayed suspended with no restoration date; ARTEX naming
  remains Ivanti's claim without published technical evidence, and
  no new primary was retrieved this sweep.
- CVERC NemesIIS worm: Dec 25-26 secondaries stay consistent on
  scanning ports 80/443 and fetching botnet/stealer/ransomware
  payloads over HTTP/FTP, but indicator planes now mix (scheduled
  task names differ between reports, and one Dec 26 update merges
  the ESET Autohunt autohunt/1.0 reporting plane into the CVERC
  account). Official primary still not retrieved; relation to
  Autohunt still unresolved, so the planes stay separate.
- CERT-FR C4, Bi.Zone Cairn/ARTEX, devwr SyncHost, Blackfish
  operator 3, Kaspersky more-than-1,000-organizations count, and
  Seker pre-disclosure claim: unchanged frozen, primaries not
  retrieved or secondary only.

Quarantine (both Grade D/E, Hypothesized/Unverified, lead-only):
- Dec 26 syntheses and mirrors of the SOCRadar Dec 23, Microsoft
  Dec 23 Behind-the-prompts, and DOJ Dec 16 planes: repeats,
  citogenesis risk, no corroboration value.
- A DFIR-handbook ARTEX CVE list (including CVE-2026-145659, Dec 6,
  and a prebuilt-image backdoor claim): single secondary over older
  planes, lead only until the advisories are read directly.
- Telegram/paste/anon sweep: no new lead found. oss-security: no
  results. Full-disclosure: only the Dec 9 Snort rules notice, old.
- CT/DNS/BGP sweep: no new trace established. Wayback-diff sweep:
  no new incident trace established.
- Non-English sweep: repeats of known planes beyond the frozen
  CVERC, CERT-FR and Bi.Zone items above.

## Orlando Health Dec 26 (victim primary, verdict null)
Orlando Health updates page: systems taken offline evening Dec 20,
"actively defending against Artex, an AI-enabled hacking tool";
Dec 24 MyChart partial, scheduling/refills/bill-pay down; Dec 25
watermarked paper prescriptions authorized, Epic delivering 400 secure
Chromebooks, password resets; Dec 26 believes contained, seeking
consultant clean-bill attestation before Epic restoration planning.
ERs open, paper charting. Initial access undisclosed, patient-data
theft neither confirmed nor denied by Orlando Health.
Three proposed class actions (allegations, none certified): two cite
Vortex Nov 19 claim 10.91GB/>21,000 files — month before outage,
unverified by Orlando Health, no public Vortex-ARTEX link established,
separate plane; third nurse disability/FMLA outage harm.
SOCRadar Dec 23-24 government/defense findings already recorded above;
not duplicated here.
Sources: orlandohealth.com/updates (primary), BleepingComputer/TNW
secondary Dec 26.

## Dark-web passive check Dec 26 (Grade D/E leads)
No Tor/onion access. Public secondary/monitoring records only:
ARTEX 0.6.0 offered on cybercrime forum Dec 12 (single synthesis);
FBI 1,600+ open ARTEX consoles early November (secondary, primary
FLASH known); ThreatLocker Orlando attack wave, FBI several Orlando
ARTEX reports (WESH secondary). Vortex Nov 19 listing via leak-site
monitoring records, unverified. All lead-only, verdict null.

## ARTEX research crawler Dec 26 (Rust+Python, bounded)
`tools/artex-crawler/`: Python orchestration (supplied URLs only,
256KB cap, 1s delay, Server banner, SHA256, fetched_utc, keyword/CVE
match, observed/matched distinct, verdict null, never auto-promote);
Rust banner-ingest from supplied JSONL records only. No port scanning,
auth, exploitation, arbitrary internet crawling. Python runner verified
against own Pages site; Rust cargo UNTESTED unavailable locally.

## Telegram/WhatsApp surface Dec 26 (passive, Grade D/E)
BaaRai/ARTEX issue #5 (2026-10-09): OpenClaw-style Telegram bot to
drive ARTEX, outbound notify exists, inbound bridge proposed,
chat-id whitelist mandatory, remote approvals, WhatsApp adapter out
of scope v1 transport-agnostic later. Dev-plane only, not run.
Public reporting leads: Telegram BNCT defacements Dec 16, WhatsApp
'N.E.M.E.S.I.S X' mass-hitter post Dec 16 (SentinelOne secondary),
Telegram exploit video Dec 14 secondary. No channel joining, no
downloads, names/dates only. Monitor via public search in crawlers.

## TechTarget/TrendAI Dec 22 (secondary)
TrendAI reviewed nine AOFs: automate familiar techniques faster/
persistently, noisy repetitive trails aid detection, capability not
real-world effectiveness, 72 forum/Telegram posts little widespread
underground use. FBI <3h targeting-to-privileged cited, TrendAI tests
minutes. Frameworks: ARTEX Go planner/workers/recording proxy fork
deleted, Strix, Shannon source-first, PentestGPT, HexStrike ~90 tools/
150 MCP, CyberStrikeAI ~90 + C2/WebShell. Microsoft supply-chain
possible ARTEX derivative hundreds orgs, presence not attribution.
Forrester: patch fast, MDR routine, bounded agent autonomy, fake-
credential traps rotated, purple-team timing, zero trust.

## Pages sync crawler Dec 26
`tools/pages_sync.py`: checks remote head vs live Pages markers,
backs up snapshot record (utc/head/pages SHA256) to local JSONL;
GitHub repo is cloud backup. Credit remains Aadi's, pushes receipted
after, never silent. Pages rebuild itself is GitHub-side; crawler
detects lag, does not force rebuild.
## Dual crawler Dec 26 PM (3-state referee, verdict null)

Keep (agree + Grade A/B/C primary):
- WatchGuard Red Cell primary, Dec 14 update, retrieved Dec 26 (missed
  by earlier sweeps): 867 post-exploitation commands run as w3wp.exe
  children Dec 9-10 in WatchGuard customer telemetry. Command events,
  not hosts or intrusions; automated tools re-run checks. Payload
  download/execution 170 events (19.6%), ASP.NET machineKey theft 163
  (18.8%), code-execution verification 148, discovery 143. One chain
  labels status ARTEX-FLEET-DL/PROC/REUSE around v8agent.exe;
  WatchGuard calls this a strong lead, explicitly not confirmed
  attribution. Auto-generated keys read from registry AutoGenKeys and
  by in-process reflection: no machineKey in config does not mean
  safe; rotate and invalidate sessions. Some data left Base64-encoded
  through the exploit's own HTTP response, no new outbound connection.
  Hunt markers: svc_iis* / auditor new local accounts,
  LocalAccountTokenFilterPolicy=1, NEMESIIS strings in w3wp.exe child
  command lines. Source: watchguard.com/wgrd-red-cell/blog/
  red-cell-alert-nemesiis-cve-2026-142748
- Decoy-repo Git trace: vunokfertoas/artex. Dec 24 analysis (Stringers)
  traced a stock-scoring script created Dec 18, renamed ARTEX Dec 22,
  history force-pushed, 512 stars / 11 forks, running one line.
  Reproduced outside that channel Dec 26 via GitHub repository search:
  repo exists, created 2026-12-18, 580 stars / 12 forks, not a fork.
  Name and metadata only; nothing downloaded or run. Star counts in
  the ARTEX name-space are not adoption evidence; assume decoys.
- Fork dev-plane trace, issue text only: BaaRai/ARTEX #2312 (Dec 26,
  archived-task overview UI request); mkilijanek/ARTEX #708 (Dec 26,
  test data race on streamRecheckInterval). Dev plane only, fork
  behaviour is not original-ARTEX behaviour.

Freeze (disagree or primary not retrieved):
- Ivanti/Storm-3429, CVERC worm vs ESET Autohunt relation, CERT-FR C4,
  Bi.Zone, devwr SyncHost, Blackfish, Kaspersky >1,000-org count,
  Seker: unchanged; no new primary retrieved this sweep.
- Orlando Health: Dec 26 secondaries repeat the victim-primary
  contained-believed update already recorded above; still no published
  technical ARTEX evidence, initial access and data access unknown.

Quarantine (both Grade D/E, lead-only):
- Dec 26 mirrors and syntheses of SOCRadar Dec 23, Check Point Dec 16,
  Hunt.io Hermes/ARTEX, Microsoft Dec 23, and Okta O-UNC-103 planes;
  a CVE-2026-151898 detection-rule page and directory listings.
  Mirrors are not corroboration.
- Telegram/paste/anon: no new lead. oss-security: none.
  Full-disclosure: Dec 9 Snort notice only, old. CT/DNS/BGP/Wayback:
  no new trace established. Non-English: SOCRadar repeats only.

## Audit fixes Dec 26
research_crawler rejects DTD/ENTITY before XML parse, URL output
escaped; honeypot query LIMIT 1000; validate verdict aligns spec
(null/hypothesized/demonstrated/disputed/retracted). Decision Receipt
override_by/lock_expires_utc committed in PROVENANCE_SPEC.md.


## Dual crawler Dec 26 evening (3-state referee, verdict null)

Keep (agree + Grade A/B/C primary):
- Fork dev-plane Git trace, issue text only, created after the
  Dec 26 PM sweep: mkilijanek/ARTEX #738 (22:41Z Dec 26)
  scripts/backup.sh sets no umask, so database/evidence archives
  (and the evidence public-ID key) can be world-readable under a
  022 caller umask; procedure-only umask 077 in docs does not
  enforce it. #737/#730 (Dec 26) evidence-ID key-check and
  first-upgrade initialisation, titles/scope only. Dev plane only:
  fork behaviour is not original-ARTEX behaviour, reported defects
  are not a demonstrated bypass here. Defensive keeper: an ARTEX
  backup/archive is a credential-and-evidence store; private modes
  must be enforced by the tool, not the operator's shell.
  https://github.com/mkilijanek/ARTEX/issues/738

Freeze (disagree or primary not retrieved):
- Ivanti/Storm-3429: Dec 26 secondaries citing Ivanti's advisory
  (last changed Dec 24) and status page agree commercial ITSM was
  still suspended at 19:10Z Dec 26 with no restoration estimate
  and advance notice promised; ARTEX naming remains Ivanti's claim
  without published technical evidence. A Dec 26 Cloud Security
  Alliance concentration note is secondary analysis, not a new
  primary. https://cyphrq.com/posts/ivanti-itsm-cloud-security-incident-2026/
- CVERC worm vs ESET Autohunt relation, CERT-FR C4, Bi.Zone,
  devwr SyncHost, Blackfish, Kaspersky more-than-1,000-org count,
  Seker: unchanged; no new primary retrieved this sweep. French
  Dec 26 coverage repeats the Dec 21 C4 note (secondary plane).
- Orlando Health: Dec 26 secondaries repeat the victim-primary
  contained-believed update already recorded above; still no
  published technical ARTEX evidence.

Quarantine (both Grade D/E, lead-only):
- Dec 26 evening mirrors/syntheses of Check Point Dec 16,
  SOCRadar Dec 23, DOJ Dec 16 and Microsoft planes. Mirrors are
  not corroboration.
- Telegram/paste/anon: no new lead; older chatbridge-leak CVE and
  exposed-server claims are names/dates only, no access.
  oss-security: none. Full-disclosure: Dec 9 Snort notice only,
  old. CT/DNS/BGP/Wayback: no new trace established.
  Non-English: repeats only.


## Dual crawler Dec 27 (3-state referee, verdict null)

Keep (agree + Grade A/B/C primary):
- AQ Life EGG-NAVI, victim primary Dec 25 retrieved via Japanese
  reporting Dec 26-27 (missed by earlier sweeps): external
  investigator attributes intrusion to CVE-2026-142748; first
  attempt Dec 9, customer data sent out Dec 10, about 780,000
  records leaked (records, not people; revised down from about
  810,000 rows), including names, addresses, phone, email,
  customer numbers and portal login IDs/passwords. No billing/
  sales-detail exfiltration found, no database tampering found,
  no bank/card numbers held. Passwords reset en masse; admin
  service resumed Dec 15, customer service from Dec 16. No ARTEX
  naming by AQ Life: NemesIIS victim plane only, actor unknown.
  Sources: aqlife.co.jp Dec 25 notice (primary, Japanese),
  sbbit.jp Dec 26 secondary.
- ReversingLabs NukeRAT primary, Dec 23, retrieved Dec 27:
  118 files first seen Aug 29-Dec 23 grouped to 61 builds;
  three modified versions (wess, insights, Vikot) add persistence,
  credential theft, hidden VNC, signed-driver memory access,
  UAC bypass and Dropbox C2 absent from public source. Huntress
  Dec 9 reported NukeRAT after NemesIIS exploitation. 43 team
  servers identified via Shodan without connecting; 19 also
  hosted other C2/AI tools, ARTEX among them on some. RL caution
  kept verbatim in scope: co-hosting does not show AI agents
  controlled implants or that co-located tools shared an operator.
  Hashes unreliable (per-config compile); hunt behaviour/network.
  Source: reversinglabs.com/blog/threat-researchers-notebook-nukerat
- Etugen exposed-swarm primary, Dec 25: one exposed ARTEX runtime
  (directory names/counts only here, no access by this research)
  with transcripts for Dec 9-15, 41 tasks and 19 expeditions
  against anonymized Eastern European microfinance/payment targets
  then South Asian/international iGaming, human OTP handoff and
  second-LLM safety-rail override prompts reported. Single-
  researcher exposed-directory plane; findings are operator-
  transcript claims, not victim-confirmed compromises. Defensive
  keeper: exposed console plus runtime directory is total
  compromise of the operator plane; guardrail bypass was social/
  prompt-level, not a framework code bypass shown here.
  Source: etugen.io/blog/artex-autonomous-swarm-financial-igaming/
- Fork dev-plane Git trace, issue text only since Dec 26 evening:
  mkilijanek/ARTEX #739/#740 test race/hang defects; BaaRai/ARTEX
  11 issues Dec 27 including #2405 Defender flagging, #2406
  credential-set templates, #2413 Docker worker OOM profiles.
  Titles/scope only. Fork behaviour is not original-ARTEX behaviour.

Freeze (disagree or primary not retrieved):
- China payment firms: Caixin Dec 26 (Reuters Dec 27 secondary)
  reports 50+ third-party payment institutions' bank-enterprise
  direct-link settlement accounts hit with AI tools, latest wave
  Dec 24 night, one firm losing several million yuan, entry via
  enterprise ERP/OA code change sending bank transfer orders.
  Caixin plane names no tool, model, CVE or actor; ARTEX and
  NemesIIS attribution are not established. A separate secondary
  .NET-flaw link is not Caixin evidence. Freeze until a primary
  or vendor plane names the tooling.
- Ivanti/Storm-3429: KB modified Dec 26 evening adds town halls
  only; commercial ITSM/ITAM still suspended Dec 27 revisit, no
  restoration date, no root-cause statement, ARTEX claim still
  Ivanti's without published technical evidence.
- Orlando Health: Dec 27 secondaries repeat Dec 26 contained-
  believed victim update; no new primary, initial access and
  data access still undisclosed.
- CVERC worm vs ESET Autohunt, CERT-FR C4, Bi.Zone, devwr,
  Blackfish, Kaspersky count, Seker: unchanged, no new primary.

Quarantine (both Grade D/E, lead-only):
- Dec 27 mirrors/syntheses of SOCRadar, Check Point, Orlando
  and Ivanti planes. Mirrors are not corroboration.
- papa-anniekey/artex__x_splunk (created Dec 25, lab-log repo)
  and 44 ARTEX-name repositories created since Dec 26: name and
  metadata only, nothing downloaded or run; assume decoys.
- Telegram/paste/anon: no new lead. oss-security: none.
  Full-disclosure/seclists: Dec 9 Snort notice only, old.
  CT/DNS/BGP/Wayback: no new trace established.
  Non-English: AQ Life and Caixin planes above; rest repeats.


## Dual crawler Dec 28 (3-state referee, verdict null)

Keep (agree + Grade A/B/C primary):
- Singapore SPF/CSA joint advisory Dec 27 (CSA ad-2026-021,
  primary page retrieved; body via CNA Dec 27 quotes):
  investigations found cybercriminals used agentic offensive
  frameworks, "particularly ARTEX", in the recent spate of
  Singapore data breaches; CyberStrikeAI and Cairn named as
  other AOF examples. Actors believed overseas; entry via
  exposed credentials/secrets, misconfigured systems and
  inadequately secured internet-facing apps/APIs. Police say
  identities of individuals possibly linked to some attacks
  are established and foreign law-enforcement assistance was
  sought; no victims, counts, names or arrests disclosed.
  Which breach used which tool is not stated: do not assign
  ARTEX to NHG Health, MoneyMax, Koufu or Aspial individually.
  Source: csa.gov.sg/alerts-and-advisories/advisories/ad-2026-021/
- Niigata University / L-Interface Academic Express 3, victim
  Dec 25 and supplier Dec 26 notices via Japanese reporting
  Dec 27-28: intrusion Dec 9-10 into the English-learning
  system, supplier names CVE-2026-142748, servers stopped
  Dec 10. 25,027 accounts possibly affected (login ID, name,
  email, faculty/department; students, staff and graduates).
  No trace of database readout found, exfiltration not ruled
  out. Most L-Interface services restored by Dec 26 third
  report; Niigata return planned Dec 28. No ARTEX naming:
  NemesIIS victim plane only, actor unknown, institution
  count undisclosed.
- Orlando Health victim updates Dec 27 (via Dec 28 trackers):
  Epic hospital-census reload to begin night of Dec 27, then
  testing at one facility; more Orlando Health and Baptist
  Health systems coming online; virtual UKG password-reset
  hours extended through Dec 28. Still no statement that
  patient or other personal data was accessed or taken, and
  no initial-access disclosure. ARTEX naming remains the
  victim's, without published technical evidence here.
- Fork dev-plane Git trace, titles only: mkilijanek/ARTEX
  #743/#744/#745/#748 (Dec 27 evening) pre-RC dependency
  residual-risk items (Go tooling, bbot Python deps, jadx/
  retirejs, openssh-client CVE-2026-60002); BaaRai/ARTEX
  commits #2429/#2426/#2425 Dec 27 night (backup perms,
  chat-bridge approvals, recording-proxy auth). Dev plane
  only; fork behaviour is not original-ARTEX behaviour.

Freeze (disagree or primary not retrieved):
- China payment firms, Dec 28 follow-ups (Yicai/Caijing/
  Jiemian via secondary synthesis): counts conflict (50+
  firms vs about ten), losses conflict (several million yuan
  vs over 10 million at one link), and a 360 tracing claim
  of an ARTEX-built platform (220,000+ CVE records, ~12,000
  PoCs, 200+ skill modules) is secondary only. No Kingdee,
  Yonyou or regulator primary retrieved naming the tooling.
  Caixin plane still names no tool/CVE/actor; freeze stands.
- Ivanti/Storm-3429: routine status updates ending Dec 27
  evening per tracker, commercial ITSM/ITAM still suspended
  Dec 28 morning, KB unchanged since Dec 26, no restoration
  date or root-cause statement; ARTEX claim still Ivanti's
  without published technical evidence.
- Honeypot ransomware-in-84-pieces, Dec 28 single-researcher
  report: NemesIIS-delivered payload typed in echo chunks
  Dec 27 evening, self-named RNSMWARE, four-language note,
  build date Dec 24 claimed, worm co-delivery claimed.
  Nothing downloaded or run by this research; family and
  actor unestablished, Autohunt relation unproven.
- CVERC worm vs ESET Autohunt, CERT-FR C4, Bi.Zone, devwr,
  Blackfish, Kaspersky count, Seker: unchanged, no new primary.

Quarantine (both Grade D/E, lead-only):
- Dec 28 mirrors/syntheses (Register year-in-review, 80-gov-
  server retellings, Ivanti/Orlando/Caixin repeats). Mirrors
  are not corroboration.
- Telegram/paste/anon: no new lead. oss-security: none found.
  Full-disclosure/seclists: Dec 9 Snort notice only, old.
  CT/DNS/BGP/Wayback: no new trace established.
  Non-English: Niigata and Caixin planes above; rest repeats.
  GitHub ARTEX-name repositories: names/metadata only,
  nothing downloaded or run; assume decoys.

## Dual crawler Dec 29 (3-state referee, verdict null)

Keep (agree + Grade A/B/C primary):
- SekuriPy/IPnoise sensor primary, Dec 28 (data to Dec 28
  16:00 UTC): 21,880 NemesIIS exploit requests from 173
  addresses Dec 10-28; 163 sent machine-name-returning code.
  Weekly addresses rose 31 to 57 to 92 (90/91/97% machine-name
  share), busiest day Dec 27 (24 addresses), no sustained
  decline by Dec 28. Sensors run no IIS: first-stage only,
  nothing succeeded there. A split-string variant never
  contains the literal marker a WAF string rule would search
  for; cookieless-token, U+2028 and WinSxS-path rules still
  match it. Only 55 of 173 addresses appear on other public
  lists checked. Same sensors saw one ARTEX address Dec 7-23
  (~460 requests, 22 services) naming itself in 2 of 236
  user-agent requests (norma/0.4, plus EHLO probe.artex.local):
  user-agent matching catches almost none of it. Captures do
  not connect ARTEX to NemesIIS: no NemesIIS request carried
  ARTEX's name and the ARTEX traffic sent no NemesIIS exploit.
  Source: sekuripy.hr/research/nemesiis-and-artex-december-2026/
- Elastic Security Labs Dec 28 infrastructure trace (historical
  Sep-early Oct banners, nothing probed here): a three-host
  Hong Kong cluster (AS133199) linked by shared SSH host keys,
  custom HTML hashes and 49 passive-DNS records, with
  CyberStrikeAI, ARTEX and PentAGI consoles on two hosts.
  Framework-default certificates appear on hundreds of
  unrelated servers and were stripped before pivoting.
  Banners prove consoles were deployed, not which tool issued
  the AWS EC2 user-data calls; indicators are stale, not a
  live hunt list.
  Source: elastic.co/security-labs (CyberStrikeAI hosts trace)
- Orlando Health victim update Dec 28 (via Dec 29 trackers):
  Epic census reconciliation 100% complete at five hospitals,
  six more moving toward completion, rest due Dec 28; first
  step toward limited Epic return, no date given. Medical-group
  offices open. Still no statement on patient-data access or
  initial access; ARTEX naming remains the victim's.
- Fork dev-plane Git trace, titles only Dec 29: mkilijanek/
  ARTEX #805 remote-MCP allowlist, #803 egress-proxy forget
  defect, #800 import perf; BaaRai/ARTEX #2582 Windows agent-
  isolation self-test failure, #2580 panel wire tools bypassing
  per-task egress proxy/audit. Dev plane only; fork behaviour
  is not original-ARTEX behaviour.

Freeze (disagree or primary not retrieved):
- China payment firms: Caixin/360 planes unchanged, secondary
  only, counts and losses still conflict, no regulator, Kingdee
  or Yonyou primary naming the tooling. Freeze stands.
- Ivanti/Storm-3429: still suspended on Dec 28 advisory, no
  restoration date or root-cause statement; January recovery
  expectation is a university-customer secondary, not Ivanti.
  ARTEX claim still Ivanti's without published technical
  evidence.
- Paribu (Dec 22, $13.58m hot wallet) preliminary victim report
  via Dec 27-28 secondaries: "reasonable suspicion" of an
  uncensored model or AI tool, no tool named. Not ARTEX
  evidence. Korea Customs Dec 25 (~860,000 travellers):
  suspected AI on speed/automation basis, no tool named,
  joint NIS/KISA inspection pending. Neither assigns ARTEX.
- Orlando Epic Dec 31 return date: single Dec 29 secondary,
  contradicts Dec 28 no-date victim plane. Freeze date only.
- Dec 29 VAPOR PANDA "new intelligence" briefing claim traces
  to CrowdStrike's Dec 10 report; no new primary retrieved.
- CVERC worm, CERT-FR, Bi.Zone, devwr, Blackfish, Kaspersky
  count, Seker, honeypot RNSMWARE: unchanged, no new primary.

Quarantine (both Grade D/E, lead-only):
- Dec 29 mirrors/syntheses (Register retellings, CMMC brief,
  year-in-review). Mirrors are not corroboration. Social posts
  Dec 29 merging Microsoft's $30 CyberStrikeAI case into ARTEX
  conflate two separate Dec 23 planes; keep them separate.
- Telegram/paste/anon: no new lead. oss-security: none found.
  Full-disclosure/seclists: Dec 9 Snort notice only, old.
  CT/BGP/Wayback: no new trace; DNS trace is the historical
  Elastic passive-DNS pivot above. Non-English: Niigata
  planned Dec 28 return still unconfirmed; rest repeats.
  GitHub ARTEX-name repositories: names/metadata only,
  nothing downloaded or run; assume decoys.


## Dual crawler Dec 30 (3-state referee, verdict null)

Keep (agree + Grade A/B/C primary):
- Orlando Health victim update Dec 29, corroborated Dec 29-30
  by multiple trackers quoting the victim updates page:
  census reconciliation nearly complete across the
  organization, expected 100% by midday Dec 29; systemwide
  Epic go-live to begin Thursday morning Dec 31, called an
  aggressive schedule. This supersedes the Dec 29 freeze
  above, which rested on a single secondary. Still no
  statement on patient-data access or initial access; ARTEX
  naming remains the victim's. Victim page itself read via
  trackers this run, not directly retrieved.
- n0debreak static analysis Dec 28, BaaRai fork at f72dd7b
  (nothing run here; analysis itself AI-assisted): two
  graphs, asset (what exists) and exploration (what was
  tried, why, result); every planning round starts a fresh
  LLM session rebuilt from persistent state; inactive
  branches compressed to digests with originals retrievable.
  Cross-task learning is human-review gated: unreviewed
  findings generate no lessons, lesson extraction is
  deterministic, ranking is rule-based not semantic, and
  the examined version does not rewrite its own code.
  Fork plane only; wild builds may differ.
  Source: n0debreak.com/blog/graph-in-the-shell/
- Fork dev-plane Git trace, titles only Dec 30: mkilijanek/
  ARTEX #832 bounded recall of approved task-scoped memory
  as untrusted context, #831 independent passive review of
  versioned finding evidence; BaaRai/ARTEX #2657 install
  failure, #2655 planner/worker uploaded-file access and
  prove_goal completion defect. Dev plane only.

Freeze (disagree or primary not retrieved):
- China payment firms: Ministry of Public Security Dec 29
  warning reported by Reuters Dec 30 and relayed Dec 29;
  ministry primary channel not retrieved this run. Reuters
  sources: big banks resuming manual corporate-payment
  checks, ERP/direct-connection path, AI role not
  independently established by Reuters. No ARTEX naming by
  MPS or Reuters; the 360 ARTEX-platform claim stays
  secondary. Incident plane strengthened, attribution
  freeze stands.
- Ivanti/Storm-3429: still suspended on Dec 29 status
  reporting, no restoration date; ARTEX claim still
  Ivanti's without published technical evidence.
- Paribu, Korea Customs, CVERC worm, CERT-FR, Bi.Zone,
  devwr, Blackfish, Kaspersky count, Seker, honeypot
  RNSMWARE: unchanged, no new primary.

Quarantine (both Grade D/E, lead-only):
- Dec 30 mirrors/recaps/syntheses (SOCRadar Dec 23 recap
  dated Dec 30, Register retellings, patch-guidance
  syntheses, tool-ranking pages). Mirrors are not
  corroboration; no new incident in any of them.
- Telegram/paste/anon: no new lead. oss-security: none
  found. Full-disclosure/seclists: Dec 9 Snort notice
  only, old. CT/DNS/BGP/Wayback: no new trace.
  Non-English: repeats only. GitHub ARTEX/NemesIIS-name
  repositories and releases: names/metadata only, nothing
  downloaded or run; assume decoys.

## Dual crawler Dec 31 (3-state referee, verdict null)

Keep (agree + Grade A/B/C):
- Orlando Health victim update Dec 30, victim page read
  directly Dec 31 (orlandohealth.com/updates, not via
  trackers this run): census reconciliation at 100% across
  the organization and maintained in real time; Epic
  go-live to begin Thursday Dec 31 with go-live teams
  monitoring (page still prospective at fetch, completion
  not established); payroll committed as scheduled Monday
  Jan 4; 502 surgeries and 140 endoscopy procedures
  completed the prior day. Still no statement in the
  sections read on patient-data access or initial access;
  ARTEX naming remains the victim's.
- Fork dev-plane security design, titles/body Dec 31:
  mkilijanek/ARTEX #840 offline detection-reference lookup
  for the finding-bound detector and #839 reporting
  reference availability separately from verified telemetry
  coverage. Design only, post-v0.9.0m, default off, blocked
  on Security-Detections-MCP hardening gate; references
  not to reach planner/worker/target execution and not
  marked validated. Dev plane only, not shipped.

Freeze (disagree or primary not retrieved):
- China payment firms: Cailianshe Dec 31 via secondary
  reporting a dense wave of cybersecurity risk alerts to
  payment institutions across north, east and south China
  explicitly flagging AI risk, one cross-border institution
  confirming recent attacks with no losses so far. Primary
  notices not retrieved; no ARTEX naming in that report;
  the 360 ARTEX-platform claim stays secondary and the
  Caixin count/loss conflicts stand. Alert-wave status
  changed, attribution freeze stands.
- Ivanti still suspended at Dec 30 check, no restoration
  date; Singapore CSA/SPF Dec 27 advisory unchanged.

Quarantine (both Grade D/E, lead-only):
- StopARTEX Dec 31 synthesis and IOC counts (48 behaviors;
  5,928 addresses week to Dec 29, 8,585 total): provenance
  and counting methodology not established in sources
  retrieved, counts not promoted, mirrors not corroboration.
- Dec 31 mirrors/recaps/syntheses; ReversingLabs NukeRAT
  Dec 23 recirculated Dec 30-31, not new; Etherscan Dec 29
  resolved notice pre-dates watermark.
- Telegram/paste/anon: no new lead. oss-security: none
  found. Full-disclosure/seclists: old only. CT/DNS/BGP/
  Wayback: no new trace. Routine fork titles skipped.

## Dual crawler Jan 1 (3-state referee, verdict null)

Keep (agree + Grade A/B/C):
- Orlando Health victim primary Dec 31, direct page read
  Jan 1 (orlandohealth.com press release, not trackers):
  planned Epic restoration successfully completed as
  scheduled Dec 31 across Florida and Alabama facilities,
  superseding the Dec 31 prospective go-live; phased
  reconnection of additional systems continuing; all
  hospitals/facilities remained open. Still no statement
  in the release on patient-data access or initial access;
  ARTEX naming remains the victim's, release says only
  AI-enabled cyberattack.
- ARTEX 0.7.3 advisory batch, gap catch (release Dec 30,
  CVE assignment Dec 31 00:39 UTC, both pre-watermark and
  absent from this README until now; surfaced in Jan 1
  reporting): BaaRai release notes resolve 69 published
  advisories; shared-browser flaws GHSA-gm49-hfpg-94jq
  (CVE-2026-162819) and GHSA-pvm4-cqq9-43gf
  (CVE-2026-162826), project High 8.2/8.0 vs VulnCheck
  9.3, affected 0.7.2 and earlier, opt-in shared browser
  required. Secondary reports read the advisories, CVE
  records and 0.7.2/0.7.3 diff; primary advisories not
  directly retrieved this run. Target page reaching panel
  code execution is boundary failure, dev/operator plane,
  not victim attribution.
- OffSeq Mirage honeypot sensor primary, last seen
  2027-01-01 12:10 UTC: 97,413 CVE-2026-142748
  exploitation attempts from 546 distinct source IPs in
  last 30 days, first observed Dec 10. Own counting
  plane only: decoy hits, not compromises, not summed
  with Huntress/Check Point/SekuriPy counts; top network
  concentration noted in source. Captures do not connect
  ARTEX to NemesIIS.

Freeze (disagree or primary not retrieved):
- China payment firms: MIIT/NVDB Dec 31 second risk
  notice via secondary reporting, AI tools exploiting
  high-risk flaws and weakly authenticated APIs to forge
  payment instructions via bank-enterprise links, after
  MPS Dec 29 warning. Primary notice not retrieved; no
  ARTEX naming; Caixin count/loss conflicts and 360
  secondary claim stand. Alert status changed,
  attribution freeze stands.
- Ivanti still suspended at Dec 31 check, no restoration
  date, unchanged. Singapore CSA/SPF Dec 27 advisory
  unchanged.

Quarantine (both Grade D/E, lead-only):
- Jan 1 mirrors/recaps/monthly syntheses; StopARTEX
  recirculated in non-English reporting, provenance
  still not established; Vortex leak-site claim against
  Orlando Health unconfirmed and not tied to ARTEX in
  sources retrieved, names only, no access.
- Telegram/paste/anon: no new lead. oss-security: none
  found. Full-disclosure/seclists: old only. CT/DNS/BGP/
  Wayback: no new trace. Routine fork titles skipped.

## Mirror
Canonical: https://1243353366.github.io/nemesiis-artex-research/ Fork mirror: https://github.com/1243353366/project_mantis (research copy redirects here).
