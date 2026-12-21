#!/usr/bin/env python3
"""Read-only, report-only hygiene checks for the research repository."""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import hashlib
import http.client
import ipaddress
import json
import re

import socket
import ssl
import sys
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit

REQUIRED_FIELDS = (
    "independence_group_id",
    "evidence_grade",
    "epistemic_bucket",
    "verdict",
    "fetched_utc",
    "snapshot_sha256",
    "alternatives_checked",
    "drafted_by",
    "verified_by",
)
ARTIFACT_DIRS = ("offline", "tools", "fixtures")
URL_RE = re.compile(r"https?://[^\s<>\"')\]]+", re.IGNORECASE)
MARKDOWN_LINK_RE = re.compile(r"\]\(\s*(?:<([^>]+)>|([^\s)]+))")
TRUNCATED_HASH_RE = re.compile(r"\b([0-9a-f]{8})(?:\.{3}|…)", re.IGNORECASE)
PLACEHOLDER_RE = re.compile(r"<[^>]*>|\b(?:TBD|TODO)\b", re.IGNORECASE)
MAX_EXTERNAL_LINKS = 200
LINK_TIMEOUT_SECONDS = 6


def add(findings: list[tuple[str, str]], level: str, message: str) -> None:
    findings.append((level, message))


def read_text(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return None


def safe_repo_path(root: Path, relative: str) -> Path | None:
    try:
        resolved_root = root.resolve()
        resolved_path = (root / relative).resolve()
    except OSError:
        return None
    return resolved_path if resolved_path.is_relative_to(resolved_root) else None


def has_placeholder(value: object) -> bool:
    if isinstance(value, str):
        return bool(PLACEHOLDER_RE.search(value))
    if isinstance(value, dict):
        return any(has_placeholder(item) for item in value.values())
    if isinstance(value, list):
        return any(has_placeholder(item) for item in value)
    return False


def is_excluded(path: str, config: str) -> bool:
    flow = re.search(r"^exclude:\s*\[([^\]]*)\]", config, re.M)
    patterns=[]
    if flow: patterns=[x.strip().strip("'\"") for x in flow.group(1).split(",") if x.strip()]
    match = re.search(
        r"(?ms)^exclude:\s*\n((?:[ \t]+-[^\n]*\n?)*)",
        config,
    )
    lines = patterns + (match.group(1).splitlines() if match else [])
    for line in lines:
        pattern = re.sub(r"^\s*-\s*", "", line).strip().strip("'\"")
        if not pattern:
            continue
        pattern = pattern.rstrip("/")
        if path == pattern or path.startswith(pattern + "/"):
            return True
        if pattern.endswith("/**") and (
            path == pattern[:-3].rstrip("/")
            or path.startswith(pattern[:-3].rstrip("/") + "/")
        ):
            return True
    return False


def validate_sources(
    root: Path,
    findings: list[tuple[str, str]],
    now: dt.datetime,
    stale_days: int,
) -> None:
    path = safe_repo_path(root, "sources.json")
    if path is None or not path.is_file():
        add(findings, "ERROR", "sources.json is missing.")
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        add(findings, "ERROR", f"sources.json is not valid JSON: {exc}")
        return
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        add(findings, "ERROR", "sources.json must be an object with an entries array.")
        return

    for index, entry in enumerate(data["entries"], start=1):
        label = f"sources.json entry {index}"
        if not isinstance(entry, dict):
            add(findings, "ERROR", f"{label} must be an object.")
            continue
        if has_placeholder(entry):
            add(findings, "ERROR", f"{label} contains a placeholder string.")
        for field in REQUIRED_FIELDS:
            if field not in entry:
                add(findings, "ERROR", f"{label} is missing required field `{field}`.")
                continue
            value = entry[field]
            if field not in ("verdict","alternatives_checked") and (
                value is None
                or isinstance(value, str) and not value.strip()
                or isinstance(value, (list, dict)) and not value
            ):
                add(findings, "ERROR", f"{label} field `{field}` must not be empty.")

        digest = entry.get("snapshot_sha256")
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", digest):
            add(findings, "ERROR", f"{label} `snapshot_sha256` must be a full 64-character SHA-256.")

        if entry.get("evidence_grade") not in ("A","B","C","D","E"):
            add(findings,"ERROR",f"{label} evidence_grade must be A-E.")
        if entry.get("epistemic_bucket") not in ("primary","secondary","reported-only","hypothesized","empirically-demonstrated","quarantined"):
            add(findings,"ERROR",f"{label} epistemic_bucket invalid.")
        if entry.get("verdict") not in (None,"hypothesized","demonstrated","disputed","retracted"):
            add(findings,"ERROR",f"{label} verdict invalid.")
        if entry.get("drafted_by") and entry.get("drafted_by")==entry.get("verified_by"):
            add(findings,"ERROR",f"{label} drafted_by must differ from verified_by.")
        fetched = entry.get("fetched_utc")
        if isinstance(fetched, str):
            try:
                fetched_at = dt.datetime.fromisoformat(fetched.replace("Z", "+00:00"))
                if fetched_at.tzinfo is None:
                    raise ValueError("timezone is required")
                age = now - fetched_at.astimezone(dt.timezone.utc)
                if age < dt.timedelta(minutes=-5):
                    add(findings, "WARN", f"{label} `fetched_utc` is in the future.")
                elif age > dt.timedelta(days=stale_days):
                    add(
                        findings,
                        "WARN",
                        f"{label} snapshot is older than {stale_days} days "
                        f"({fetched_at.date().isoformat()}).",
                    )
            except ValueError as exc:
                add(findings, "ERROR", f"{label} `fetched_utc` must be timezone-aware ISO 8601: {exc}.")
        elif fetched is not None:
            add(findings,"ERROR",f"{label} `fetched_utc` must be a string.")

        if str(entry.get("verdict", "")).casefold() == "demonstrated":
            if entry.get("evidence_grade") not in ("A","B","C"):
                add(findings,"ERROR",f"{label} demonstrated claims need evidence_grade A/B/C.")
            alternatives = entry.get("alternatives_checked")
            if not isinstance(alternatives, list):
                add(findings, "ERROR", f"{label} demonstrated claims need an alternatives_checked array.")
            else:
                distinct = {
                    str(item).strip().casefold()
                    for item in alternatives
                    if str(item).strip() and not PLACEHOLDER_RE.search(str(item))
                }
                if len(distinct) < 2:
                    add(
                        findings,
                        "ERROR",
                        f"{label} demonstrated claims need at least two distinct alternatives_checked.",
                    )


def markdown_links(text: str) -> tuple[set[str], set[str], set[str]]:
    text = re.sub(r"(?ms)^```.*?^```\s*", "", text)
    text = re.sub(r"`[^`]*`", "", text)
    targets = {
        (match.group(1) or match.group(2)).strip().strip("'\"")
        for match in MARKDOWN_LINK_RE.finditer(text)
    }
    urls = {
        match.rstrip(".,;:!?")
        for match in URL_RE.findall(text)
    }
    external: set[str] = set()
    external.update(urls)
    local: set[str] = set()
    invalid: set[str] = set()
    for target in targets:
        try:
            parsed = urlsplit(target)
        except ValueError:
            invalid.add(target)
            continue
        if parsed.scheme.lower() in {"http", "https"}:
            external.add(target)
        elif not parsed.scheme and not target.startswith("//"):
            local.add(target)
    return external, local, invalid


def _request_url(url: str) -> tuple[int | None, str]:
    current = url
    for _ in range(6):
        try:
            parsed = urlsplit(current)
        except ValueError as exc:
            return None, f"malformed URL: {exc}"
        scheme = parsed.scheme.lower()
        if scheme not in {"http", "https"} or not parsed.hostname:
            return None, "unsupported URL scheme or missing host"
        if parsed.username or parsed.password:
            return None, "URL contains user information"
        try:
            port = parsed.port or (443 if scheme == "https" else 80)
        except ValueError as exc:
            return None, f"invalid port: {exc}"
        if port != (443 if scheme == "https" else 80):
            return None, "nonstandard URL port was not checked"

        try:
            addresses = socket.getaddrinfo(
                parsed.hostname, port, type=socket.SOCK_STREAM
            )
        except OSError as exc:
            return None, f"DNS lookup failed: {exc}"
        public_ips = []
        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])
            if ip.is_global:
                public_ips.append(str(ip))
        if not public_ips:
            return None, "host did not resolve to a public IP address"

        sock = None
        connection = None
        try:
            sock = socket.create_connection(
                (public_ips[0], port), timeout=LINK_TIMEOUT_SECONDS
            )
            if scheme == "https":
                sock = ssl.create_default_context().wrap_socket(
                    sock, server_hostname=parsed.hostname
                )
            connection = http.client.HTTPConnection(
                parsed.hostname, port, timeout=LINK_TIMEOUT_SECONDS
            )
            connection.sock = sock
            path = urlunsplit(("", "", parsed.path or "/", parsed.query, ""))
            host_header = parsed.hostname
            if parsed.port:
                host_header = f"{host_header}:{parsed.port}"
            connection.request(
                "HEAD",
                path,
                headers={
                    "Host": host_header,
                    "User-Agent": "ResearchHygieneAudit/1.0",
                    "Connection": "close",
                },
            )
            response = connection.getresponse()
            status = response.status
            location = response.getheader("Location")
            if status in {405, 501}:
                connection.close()
                connection = None
                sock = None
                sock = socket.create_connection(
                    (public_ips[0], port), timeout=LINK_TIMEOUT_SECONDS
                )
                if scheme == "https":
                    sock = ssl.create_default_context().wrap_socket(
                        sock, server_hostname=parsed.hostname
                    )
                connection = http.client.HTTPConnection(
                    parsed.hostname, port, timeout=LINK_TIMEOUT_SECONDS
                )
                connection.sock = sock
                connection.request(
                    "GET",
                    path,
                    headers={
                        "Host": host_header,
                        "Range": "bytes=0-0",
                        "User-Agent": "ResearchHygieneAudit/1.0",
                        "Connection": "close",
                    },
                )
                response = connection.getresponse()
                status = response.status
                location = response.getheader("Location")
            if status in {301, 302, 303, 307, 308} and location:
                current = urljoin(current, location)
                continue
            return status, ""
        except (OSError, ssl.SSLError, http.client.HTTPException, ValueError) as exc:
            return None, f"request failed: {exc}"
        finally:
            if connection is not None:
                connection.close()
            elif sock is not None:
                sock.close()
    return None, "too many redirects"


def check_links(root: Path, findings: list[tuple[str, str]]) -> None:
    external: set[str] = set()
    for name in ("README.md", "PROVENANCE_SPEC.md"):
        path = safe_repo_path(root, name)
        text = read_text(path) if path is not None and path.is_file() else None
        if text is None:
            add(findings, "ERROR", f"{name} is missing or unreadable.")
            continue
        file_urls, local_links, invalid_links = markdown_links(text)
        external.update(file_urls)
        for target in sorted(invalid_links):
            add(findings, "ERROR", f"Malformed Markdown link in {name}: `{target}`.")
        for target in sorted(local_links):
            path_part = urlsplit(target).path
            if not path_part:
                continue
            decoded = Path(path_part)
            resolved = (path.parent / decoded).resolve()
            if not resolved.is_relative_to(root.resolve()) or not resolved.exists():
                add(findings, "ERROR", f"Broken local Markdown link in {name}: `{target}`.")

    links = sorted(external)
    if len(links) > MAX_EXTERNAL_LINKS:
        add(
            findings,
            "WARN",
            f"External URL check capped at {MAX_EXTERNAL_LINKS}; "
            f"{len(links) - MAX_EXTERNAL_LINKS} additional links were not checked.",
        )
        links = links[:MAX_EXTERNAL_LINKS]

    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as executor:
        results = list(executor.map(_request_url, links))
    for url, (status, error) in zip(links, results):
        if error:
            add(findings, "WARN", f"Could not verify URL `{url}`: {error}.")
        elif status is not None and 400 <= status < 500 and status not in {403, 429}:
            add(findings, "ERROR", f"Broken URL (HTTP {status}): `{url}`.")
        elif status is not None and status >= 500:
            add(findings, "WARN", f"URL returned HTTP {status}: `{url}`.")
        elif status in {403, 429}:
            add(findings, "WARN", f"URL could not be verified (HTTP {status}): `{url}`.")


def check_repository_files(root: Path, findings: list[tuple[str, str]]) -> str | None:
    readme = safe_repo_path(root, "README.md")
    if readme is None or not readme.is_file():
        add(findings, "ERROR", "README.md is missing or unreadable.")
        return None
    try:
        digest = hashlib.sha256(readme.read_bytes()).hexdigest()
        readme_text = readme.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        add(findings, "ERROR", f"README.md is missing or unreadable: {exc}.")
        return None

    for line_number, line in enumerate(readme_text.splitlines(), start=1):
        for match in TRUNCATED_HASH_RE.finditer(line):
            add(
                findings,
                "WARN",
                f"README.md:{line_number} contains a truncated 8-character hash "
                f"`{match.group(1)}...`.",
            )

    if not any((root / name).is_file() for name in ("LICENSE", "LICENSE.md", "LICENSE.txt")):
        add(findings, "ERROR", "No root LICENSE file was found.")

    config_path = safe_repo_path(root, "_config.yml")
    config = read_text(config_path) if config_path and config_path.is_file() else ""
    for directory in ARTIFACT_DIRS:
        path = safe_repo_path(root, directory)
        if path is None or not path.is_dir() or not any(path.rglob("*")):
            add(findings, "ERROR", f"Expected artifact directory `{directory}/` is missing or empty.")
        elif is_excluded(directory, config):
            add(findings, "ERROR", f"Artifact directory `{directory}/` is excluded from the published site.")

    spec_path = safe_repo_path(root, "PROVENANCE_SPEC.md")
    spec_text = read_text(spec_path) if spec_path and spec_path.is_file() else None
    if spec_text is None:
        add(findings, "ERROR", "PROVENANCE_SPEC.md is missing or unreadable.")
    else:
        for field in REQUIRED_FIELDS:
            if field not in spec_text:
                add(findings, "ERROR", f"Cross-document mismatch: PROVENANCE_SPEC.md does not define `{field}`.")

    for line_number, line in enumerate(readme_text.splitlines(), start=1):
        for directory in ARTIFACT_DIRS:
            if re.search(rf"(?<!\w){re.escape(directory)}/", line):
                target = safe_repo_path(root, directory)
                if target is None or not target.is_dir():
                    add(
                        findings,
                        "ERROR",
                        f"Cross-document mismatch: README.md:{line_number} references missing `{directory}/`.",
                    )
                    break
    return digest


def new_unverified_claims(root: Path, base: Path | None) -> list[str]:
    if base is None:
        return []
    current_path = safe_repo_path(root, "README.md")
    previous_path = safe_repo_path(base, "README.md")
    current = read_text(current_path) if current_path and current_path.is_file() else None
    previous = read_text(previous_path) if previous_path and previous_path.is_file() else None
    if current is None or previous is None:
        return ["README.md could not be compared with the base version."]
    previous_lines = set(previous.splitlines())
    added: list[str] = []
    for line_number, line in enumerate(current.splitlines(), start=1):
        clean = line.strip()
        if clean in previous_lines or len(clean) < 30:
            continue
        if clean.startswith(("#", "```", "|---", "<!--")):
            continue
        if re.fullmatch(r"[-*_`| :]+", clean):
            continue
        statement = re.sub(r"^\s*[-*+]\s+", "", clean)
        statement = re.sub(r"`([^`]*)`", r"\1", statement)
        if not statement:
            continue
        if len(statement) > 240:
            statement = statement[:237].rstrip() + "..."
        added.append(f"README.md:{line_number}: {statement}")
        if len(added) == 20:
            break
    return added


def run_audit(
    root: Path,
    base: Path | None = None,
    stale_days: int = 90,
    check_external_links: bool = True,
) -> str:
    findings: list[tuple[str, str]] = []
    digest = check_repository_files(root, findings)
    validate_sources(root, findings, dt.datetime.now(dt.timezone.utc), stale_days)
    if check_external_links:
        check_links(root, findings)

    claims = new_unverified_claims(root, base)
    report = ["# Research hygiene audit", ""]
    if digest:
        report.append(f"- README.md SHA-256: `{digest}`")
    report.append(f"- Snapshot staleness threshold: {stale_days} days.")
    report.append("- Report-only: no repository source files were modified.")
    report.append("")

    errors = [message for level, message in findings if level == "ERROR"]
    warnings = [message for level, message in findings if level == "WARN"]
    report.append("## Findings")
    if not findings:
        report.append("No issues found.")
    else:
        for level, messages in (("ERROR", errors), ("WARN", warnings)):
            for message in messages[:40]:
                report.append(f"- **{level}** {message}")
            if len(messages) > 40:
                report.append(f"- **{level}** {len(messages) - 40} additional findings omitted.")
    if claims:
        report.extend(["", "## New README prose to verify"])
        report.extend(f"- {claim}" for claim in claims)
        if len(claims) == 20:
            report.append("- Additional changes may require verification.")
    return "\n".join(report) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--base", type=Path)
    parser.add_argument("--stale-days", type=int, default=90)
    parser.add_argument("--no-link-check", action="store_true")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()
    if args.stale_days < 1:
        parser.error("--stale-days must be a positive integer")
    report = run_audit(
            args.root.resolve(),
            args.base.resolve() if args.base else None,
            args.stale_days,
            not args.no_link_check,
        )
    print(report,end="")
    return 1 if args.strict and "**ERROR**" in report else 0


if __name__ == "__main__":
    sys.exit(main())
