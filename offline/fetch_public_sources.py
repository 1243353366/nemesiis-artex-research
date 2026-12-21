#!/usr/bin/env python3
"""Passive robots-aware public research fetcher. No execution/extraction/probing.
Hardening vs supplied draft: https only, redirect final-URL recorded and
cross-host redirect refused, truncation detected (MAX+1), relative snapshot
paths, robots fetch failure fails closed and is cached."""
from datetime import datetime, timezone
import hashlib, sqlite3, time
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import URLError, HTTPError
import ssl, http.client
from urllib.robotparser import RobotFileParser
USER_AGENT="AadiDefensiveResearchBot/1.0 (+offline-static-audit)"
DELAY=2.0; TIMEOUT=20; MAX_BYTES=2_000_000
def now(): return datetime.now(timezone.utc).isoformat()
class SameHostRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if (urlparse(req.full_url).hostname or "").lower() != (urlparse(newurl).hostname or "").lower():
            raise ValueError("cross-host redirect refused")
        if urlparse(newurl).scheme.lower() != "https":
            raise ValueError("non-https redirect refused")
        return super().redirect_request(req, fp, code, msg, headers, newurl)
OPENER=build_opener(SameHostRedirect)
def check_robots(url, cache):
    p=urlparse(url); base=f"https://{p.netloc}"
    if base not in cache:
        rp=RobotFileParser(); rp.set_url(base+"/robots.txt")
        try:
            req=Request(base+"/robots.txt", headers={"User-Agent":USER_AGENT})
            with OPENER.open(req, timeout=TIMEOUT) as r:
                data=r.read(250_001)
                if len(data)>250_000: raise ValueError("robots exceeds cap")
                rp.parse(data.decode("utf-8","replace").splitlines())
            cache[base]=(rp,None)
        except (URLError,HTTPError,ssl.SSLError,OSError,http.client.HTTPException,ValueError) as e:
            cache[base]=(None,f"robots_fetch_error:{type(e).__name__}")
    rp,err=cache[base]
    if err: return False,err
    ok=rp.can_fetch(USER_AGENT,url)
    return ok, "allowed" if ok else "disallowed_by_robots"
def fetch(url,out,cache=None):
    req=Request(url,headers={"User-Agent":USER_AGENT,"Accept":"text/html,application/xhtml+xml,application/xml,text/plain;q=0.9"})
    with OPENER.open(req,timeout=TIMEOUT) as r:
        status=getattr(r,"status",200); ctype=r.headers.get_content_type();
        if ctype not in ("text/html","application/xhtml+xml","application/xml","text/plain","application/json"): raise ValueError("content-type not allowed")
        body=r.read(MAX_BYTES+1); final=r.geturl()
        if cache is not None and final!=url:
            ok,why=check_robots(final,cache)
            if not ok: raise ValueError("final redirect disallowed by robots")
    if len(body)>MAX_BYTES: raise ValueError("response exceeds cap; not stored truncated")
    d=hashlib.sha256(body).hexdigest()
    name=f"{urlparse(url).netloc.replace(':','_')}_{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}_{d[:12]}.bin"
    (out/name).write_bytes(body)
    return status,d,name,final
def main():
    base=Path(__file__).resolve().parent
    urls=base/"urls.txt"; snap=base/"offline_snapshots"; snap.mkdir(exist_ok=True)
    if not urls.exists(): print("Create urls.txt"); return
    conn=sqlite3.connect(base/"nemesiis_artex_research.db"); conn.execute("PRAGMA foreign_keys=ON")
    tables={r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if not {"sources","repositories","evidence_items","audit_events"} <= tables:
        conn.executescript((base/"nemesiis_artex_research.sql").read_text(encoding="utf-8"))
    cache={}
    for line in urls.read_text(encoding="utf-8").splitlines():
        line=line.strip()
        if not line or line.startswith("#"): continue
        parts=[x.strip() for x in line.split("|")]; url=parts[0]
        group=parts[1] if len(parts)>1 and parts[1] else urlparse(url).netloc
        derived=int(parts[2]) if len(parts)>2 and parts[2] in ("0","1") else 0
        if urlparse(url).scheme.lower()!="https":
            print(f"[SKIP] non-https {url}"); continue
        allowed,robots=check_robots(url,cache); ts=now()
        if not allowed:
            conn.execute("INSERT INTO sources(url,domain,retrieved_at_utc,robots_status,independence_group,is_derived_summary) VALUES(?,?,?,?,?,?) ON CONFLICT(url) DO UPDATE SET retrieved_at_utc=excluded.retrieved_at_utc,robots_status=excluded.robots_status,independence_group=excluded.independence_group,is_derived_summary=excluded.is_derived_summary",(url,urlparse(url).netloc,ts,robots,group,derived))
            conn.execute("INSERT INTO audit_events(event_type,target_ref,detail,logged_at_utc) VALUES(?,?,?,?)",("robots_skip",url,robots,ts)); conn.commit(); print(f"[SKIP] {url} {robots}"); time.sleep(DELAY); continue
        try:
            status,digest,name,final=fetch(url,snap,cache)
            conn.execute("INSERT INTO sources(url,domain,retrieved_at_utc,robots_status,http_status,sha256_raw,local_snapshot_path,independence_group,is_derived_summary,notes) VALUES(?,?,?,?,?,?,?,?,?,?) ON CONFLICT(url) DO UPDATE SET retrieved_at_utc=excluded.retrieved_at_utc,robots_status=excluded.robots_status,http_status=excluded.http_status,sha256_raw=excluded.sha256_raw,local_snapshot_path=excluded.local_snapshot_path,notes=excluded.notes,independence_group=excluded.independence_group,is_derived_summary=excluded.is_derived_summary",(url,urlparse(url).netloc,ts,robots,status,digest,f"offline_snapshots/{name}",group,derived,f"final_url={final}"))
            conn.execute("INSERT INTO audit_events(event_type,target_ref,detail,sha256_after,logged_at_utc) VALUES(?,?,?,?,?)",("fetch_ok",url,f"HTTP {status}",digest,ts)); conn.commit(); print(f"[OK] {url} {digest[:16]}")
        except Exception as e:
            conn.execute("INSERT INTO audit_events(event_type,target_ref,detail,logged_at_utc) VALUES(?,?,?,?)",("fetch_error",url,type(e).__name__,ts)); conn.commit(); print(f"[ERR] {url} {e}")
        time.sleep(DELAY)
    conn.close()
if __name__=="__main__": main()
