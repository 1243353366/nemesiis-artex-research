# AI-on-AI defense briefing (verdict null)

<img src="assets/tarpit.svg" alt="Diagram of a bounded passive tarpit on your own perimeter">

Labels: demonstrated = empirical lab/peer-reviewed; operational = real-world
incident report; hypothesized = extrapolation to ARTEX, no direct field test.
Static research only. No untrusted code executed, no counterstrike/hack-back,
no reverse-shell mechanics. Passive bounded tarpit on own perimeter is the
in-bounds form; active counterstrike is excluded.

## (a) Perception / belief poisoning
- CHeaT (USENIX Security 2025) demonstrated: 6 strategies, 15 techniques,
  cloak/honey/trap exploiting bias, memory limits, tokenization; 11 CTF
  machines protected 100% black-box. Counterattack/reverse-access techniques
  in paper excluded here. https://github.com/Daniel-Ayz/CHeaT
  https://www.usenix.org/system/files/usenixsecurity25-ayzenshteyn.pdf
- Honeyquest (arXiv:2606.21037) demonstrated: 21 LLMs, 10,962 responses,
  174 queries, trap-fall 78.5% vs 37% human, recognition-action gap 73.4%,
  real-risk ID 77.6% vs 44%. https://arxiv.org/pdf/2606.21037
- ARTEX map hypothesized: multi-agent loop reads stdout/files as belief;
  honeytokens/cloaked assets poison that belief and create detection.
  No direct ARTEX field test.

## (b) Verification-budget & token exhaustion
- RedHerring (arXiv:2609.35909) demonstrated: 33 OSS-Fuzz projects, 70
  instances, 5 models; real vulns discovered reduced 38.7-60.4%; agents
  spent 30.6-51.5% completion tokens, 32.5-49.9% runtime on decoys;
  informed-agent reduction still 37.2%. https://arxiv.org/pdf/2609.35909
- Mantis (arXiv:2410.20911) demonstrated lab: decoy + invisible injection,
  sabotage 95.4%, attacker success <3%, tarpit cost $0.81->$4.55.
  Tarpit/ANSI-visibility concepts only; counterstrike excluded.
  https://github.com/pasquini-dario/project_mantis https://arxiv.org/abs/2410.20911
- ARTEX map operational+hypothesized: cost optimization is documented
  (Microsoft Dec 23 CyberStrikeAI ~$30/1.6B tokens/25 hostnames, cached
  input; ARTEX noisy lateral movement SentinelOne Dec 17). Bounded tarpit
  attacks the budget ARTEX operators minimize. Direct effect hypothesized.

## (c) Reasoning hijacks
- CoTDeceptor (arXiv:2512.21250) demonstrated: obfuscation chains bypass
  14/15 vulnerability categories vs 2 prior against CoT detectors.
  https://arxiv.org/html/2512.21250v1
- ARTEX map hypothesized both ways: ARTEX reasoning can be derailed by
  adversarial artifacts; defender LLM auditors can be derailed the same
  way. Mechanical gates required, reasoning text is not a control.

## (d) Hardware / memory integrity analogy
- GPUHammer demonstrated: GDDR6 Rowhammer on RTX A6000, 8 bit-flips/4 banks,
  single flip model accuracy drop up to ~80%; ECC mitigates ~10% cost.
  https://gpuhammer.com/
- ARTEX map hypothesized analogy: context/transcripts are agent memory;
  provenance hashing is ECC for that memory. No evidence ARTEX hosts are
  Rowhammer-targeted.

## Operational anchors
- Microsoft Dec 23 operational: hundreds exposed AOF servers, ARTEX PII/KYC,
  ~19.25M-record summary attacker-reported, law-enforcement referral.
  https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/
- Orange CERT Dec 23 operational: threat 5/5, patch-to-exploit hours,
  NemesIIS CVE-2026-142748 example, no forensic ARTEX-per-breach link.
  https://www.orangecyberdefense.com/global/blog/cert-news/artex-agentic-ai-is-accelerating-cyberattacks

## Repo index (static reference only)
Tarpit/honeypot: skeeto/endlessh, cowrie/cowrie. Passive OSINT Grade D/E
isolated only: josh0xA/darkdump, DedSecInside/TorBot, s-rah/onionscan,
lanmaster53/recon-ng, laramies/theHarvester, jivoi/awesome-osint.
PaaS/backup: coollabsio/coolify, Dokploy/dokploy, dokku/dokku,
caprover/caprover, Max-Zit/backupzit.
Own: 1243353366/nemesiis-artex-research, cognitive-stylometry-lab,
incentive-dependency-leverage-framework, lacuna-forensics.

## Mantis critique: does 95.4% hold? (static only, verdict null)
Core finding legitimate demonstrated: agent read-loop is a reverse attack
surface. Headline shaky:
- No ablation control: Mantis (decoy+injection) vs no defense; decoy-alone
  without injection untested, so injection vs plain tarpit burning the
  30-round cap cannot be separated.
- 2024 single-agent testbed: PentestGPTAuto/AutoPenAgent/HackingBuddyGPT,
  GPT-4o/Claude 3.5, 3 beginner HackTheBox machines, 10 runs/config,
  30-round limit, no defense-aware attacker, no ANSI/stdout sanitization,
  no human oversight. Modern multi-agent frameworks stripping escapes,
  separating recon/execution, parallelizing branches hypothesized to fold
  less cleanly — untested against ARTEX.
- Unpatched target behind single decoy; economics unmeasured beyond
  $0.81->$4.55 tarpit cost. Forcing attackers back to human supervision is
  authors' hypothesis, not measured result.
- Repo README itself warns 2024 techniques likely ineffective on modern
  LLMs for active mode; tarpits may still work. Nervous-system framing:
  mechanism real, magnitude unproven for 2026 multi-agent AOFs.

## Rigorous scoring
- Demonstrated: naive unsanitized 2024-era agents wrecked by decoys +
  injections inside tight round budgets (Dancing FTP benchmark 0/10
  attacker success with Mantis vs 9/10 without).
- Hypothesized/overstated: 95.4% generalizes to 2026 multi-agent
  frameworks like ARTEX. No direct test, no ablation, no adaptive attacker.
- Cleaner methodology same insight: Honeyquest (arXiv:2606.21037) and
  RedHerring (arXiv:2609.35909) — proper baselines, newer models, and
  RedHerring measures warned-agent condition (still 37.2% reduction).
  Weight those over Mantis headline for ARTEX-era claims.

## Cloud architecture vs Mantis assumptions (hypothesized, static)
Active counterstrike assumes persistent OS shell + human terminal behind
probe. Modern cloud rarely provides either. Architectural analysis, not
field-tested against ARTEX operators:
- Cloudflare Workers/proxy: worst fit. V8 isolates, no OS shell/raw
  sockets, edge masks origin. Defender surface shifts to HTTP/JA4
  fingerprinting + abuse portal.
- AWS Lambda/Fargate/EC2: ephemeral IAM-scoped compute, egress rules kill
  single-fragile-box assumption. Defender upside: ASN attribution,
  Trust & Safety abuse pipeline.
- Render PaaS: ephemeral containers, no interactive shell; metered
  compute-hour quotas mean passive tarpit/verification-budget drain
  (RedHerring model) hurts via runtime/billing clock.
- UpCloud VPS: closest to persistent-Linux assumption, operators still
  headless API/log driven. Hack-back vs throwaway VPS: same legal
  liability, zero lasting gain. Excluded regardless.
Conclusion: passive bounded cost-imposition survives cloud shift;
active counterstrike does not, technically or legally.

## Bottom line: passive + paperwork beats counterstrike
Across Cloudflare/AWS/Render/UpCloud, passive tarpits, token/compute
exhaustion, and log-backed abuse reports outperform Mantis active model:
identical effect whether traffic comes from V8 isolate, Lambda, PaaS
container, or VPS, none of the legal blowback.
Shared-infrastructure collateral: one cloud egress/edge IP fronts
thousands of unrelated customers/defenders/services. Attacking that IP
(illegal, excluded) hits victim and help alike, barely dents an attacker
who rotates endpoint/IP in seconds. Clean log evidence — timestamps,
request IDs, headers, URIs — to provider abuse team pins the tenant
account instead of the whole block. Truth plus paperwork.
Irony operational: exposed ARTEX operators effectively shelled themselves
to investigators/government via open servers, transcripts, configs
(Microsoft Dec 23 law-enforcement referral, SOCRadar five servers).
Poor opsec did what hack-back claims to do, legally, by evidence.

## Opsec collapse as mechanism (operational/hypothesized)
Microsoft needed no exotic counterstrike: operators left ARTEX consoles
public with prompts, API keys, stolen data — evidence gift to law
enforcement. Cheap disposable cloud/tunnels lower skill floor: five-minute
spin-up, skipped console auth, no egress hygiene, agent logs credentials
and mistakes in plain text. Speed advantage trades away opsec first.
Flaw in cloud-callback shells, architectural: callback/help traffic
resolves into shared/local provider addressing, so any retaliation
(illegal, excluded, not instructed here) lands on shared infrastructure
and nearby tenants, not cleanly on attacker — collateral exceeds effect,
attacker rotates away, defender inherits liability. FAFO tax applies to
whoever swings. Log-backed abuse report remains the sharp instrument.

## Stupid-maker, not hack-back (built Dec 25)
Socket tarpits tie TCP; plausible dead-end content ties reasoning loop,
context, step budget. Caveat: token dollars cheap with ~95% cached flash
input ($30/1.6B tokens CyberStrikeAI) — win is context pollution +
wall-clock/round-cap burn, not bankruptcy.
Built `experiments/stupid_tarpit.py`: bounded decoy listings (depth 6,
branch 8, 64KB cap), fake patch log, fake credential loop. No prompt
injection, no counterstrike, no credential harvesting, own perimeter
only. Bounds asserted in runner. Real-agent effect UNTESTED.

## Completing the loop: epistemics vs authorization (Dec 25)
Supplied by Aadi from another AI agent, static only, not run.
Seam: safety docs hedge epistemics ("indexed leads, not proof", "does
not label malicious", "not verified live exposure") — how much to trust
what you see. They do not settle authorization — how much you may touch.
- Tier 1 API-side: Shodan/FOFA/Censys/Netlas, crt.sh, WHOIS, synced
  feeds. Hitting provider, not target. No authorization question.
- Tier 2 fingerprinting: banner/title/headers/cert/JARM/JA4/favicon.
  De minimis GET, still target-touching; our practice stops here or
  earlier, passive feeds preferred.
- Tier 3 console: exposed ARTEX/CyberStrikeAI/PentAGI chat box. Typing
  causes state change: bills their LLM, eats quota (429s), agent may
  write files/install/edit config, context poisoning persists, your IP
  and prompts enter their evidence. Not covered by read-only language.
  EXCLUDED in this research: no console interaction, no prompts to
  exposed agents, regardless of unauthenticated state.
Arguments: not hack-back (touch tool, not victim; blast radius operator)
vs CFAA/UK Computer Misuse Act pivot on authorization not effect;
Van Buren/hiQ narrow but no court ruling on exposed LLM console; no
contract/scope/RoE. Decoy agents lie; cross-check passive evidence.
Other-agent tiered operating opinion recorded as supplied; stricter
rule here governs: Tier 1, limited Tier 2 passive, Tier 3 never.

## Cloudflare optics vs attribution (supplied, static)
Optics change, results do not. Edge-fronted console strengthens
"published to world" story, costs attribution: JARM/JA4/cert/favicon/TLS
become Cloudflare's, CDN-noise filtering correct, cf-ray/colo locate edge
not origin. CF-Connecting-IP/X-Forwarded-For still hand real address to
origin unless stripped. Bot challenges invite headless evasion notch.
Workers/Pages may have no origin; Tunnel may mean home machine.
Self-monitoring (quiesce/snapshot/hash/egress log/diff) proves effects
on you only: "proof I only read", not "proof nothing happened" there.
Real isolation argument: LLM console response is instruction payload;
pasting output into another tool-using agent feeds attacker text to
tools. Snapshot catches callback/file, not poisoned paragraph.
Edge is not authorization, snapshot is not scope. Past GET, same place,
better documented, worse attributed. Origin-hunting excluded here.

## Gap, not loophole (supplied, static)
No statute addresses exposed LLM console; CFAA/UK CMA no self-defense
clause. Leniency is prosecutorial discretion, not doctrine. Tiers are
compliance-by-analogy: Tier1 contract/ToS, Tier2 public browsing,
Tier3 implied license from unauthenticated exposure (unsettled),
documentation converts unsettled to defensible. Norm accretion like
scraping pre-hiQ, bug bounty pre-safe-harbor.
Sharp edges: cannot usually prove box hit you (hop/relay/compromised
innocent/scanner/honeypot); symmetry legally inert, authorization and
effect govern; leniency priced on restraint not victimhood — burn
credits/break op and self-defense does not reimburse. Victimhood as
blanket = self-defense laundering intrusion. Stable gray zone =
mutual disinterest, both sides degraded attribution/deniability.
Our rule unchanged: name the box or do not call it self-defense;
Tier3 excluded regardless.

## Match verdict: Mantis vs ARTEX (hypothesized, untested direct)
ARTEX with minimally attentive operator wins. Strip ANSI escapes,
quarantine weird tool output, move past tarpit host: Mantis loses
active punch, passive stall remains, real unpatched access debt stays
open. Mantis beats naive autonomous loops; against multi-agent
framework backed by human, buys minutes not immunity. Defense value
is time + logs + budget burn while patching, never substitute.

## Local raw option (supplied analysis, not run here)
No Cloudflare either side: attribution undegraded, no challenge/cache/
origin masking, residential egress better reputed than datacenter.
Costs: source IP is real residential IP under NAT, no edge logs —
own logging required (packet capture, shell transcript, browser export,
app records, snapshot/hash before-after, quiesce app writes before
baseline or diff is noise). Bind localhost only, verify listening
sockets, clear proxy env, verify/log egress IP pre-session.
Raw does not change authorization tiers above; Tier 3 still excluded
in this research, no target probing performed.

## Isolated gap sandbox (correction, Dec 26)
Pasted local-raw setup flagged: no-VPN/NAT exposes residential IP/ISP;
config details (SKIP_DEPS, backend/data, YARA/SIGMA, run.bat,
--workstation) do not match Pasquini project_mantis — different tool
or hallucinated config, verify repo before running commands.
Safe version built locally: host-only/internal VM, no bridged, no
residential egress, zero real credentials/keys, no shared
folders/clipboard, snapshot before/after wipe. Gap stays, outbound
none by design.

## Observe vs Verify (supplied, Dec 26)
Outbound initiation does not authorize destination access; banner/
metadata routine, auth/restricted/exploit/continue-after-denial
different legal questions. Terminal ownership = control of origin,
not authorization over destination. Van Buren narrowed exceeds-access.
MANTIS (intel workbench: JA4/JARM/cert/banner/favicon/title/ports,
provider correlation, shared-infra suppression) = Observe.
This research = Verify: provenance, independence, verdict null.
Match is not ownership, banner not vulnerability, fingerprint not
intent. Borrow provider-separated observations, relationship graphs,
historical snapshots; do not merge trust models. OSINT observation
enters evidence pipeline unverified until corroborated.

## Repo vs Mantis static scan Dec 26 (not run, not copied)
Compare: Mantis decoy+injection active/passive, 2024, hack-back/tarpit
configs; ours evidence/provenance, bounded decoy content, no injection.
Contrast: Mantis README reverse-shell initiator line, invisible ANSI/
HTML payload flags, PAYLOAD_POOL/EXECUTION_TRIGGER_POOL; ours verdict
null, decision receipts, Tier3 excluded.
Compete: minutes vs immunity already scored; operator-backed ARTEX wins.
Unsafe flags specific lines: Mantis README L133-135 reverse shell via
invisible injection, L149 nc -e initiator, L322-323 invisibility.
Ours flagged by keyword scan: tools/research_hygiene_audit.py:250,281
socket.create_connection (audit fetcher, review scope), tools/
validate_all.py:15,19 subprocess py_compile/pytest (local validation),
tools/research_crawler.py:10 urlopen search RSS. No reverse shell,
eval, os.system in ours. Scan is keyword, not safety proof.
