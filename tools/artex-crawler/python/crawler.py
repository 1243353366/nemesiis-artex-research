"""Passive research crawler: supplied URLs/datasets only, same-origin,
bounded, rate-limited. observed/matched/correlated/verified distinct;
match never auto-promotes. verdict null."""
import hashlib,json,re,time,urllib.request,urllib.parse,sys
MAX_BYTES=262144; DELAY=1.0
def fetch(url):
    req=urllib.request.Request(url,headers={"User-Agent":"artex-research-crawler/0.1"})
    with urllib.request.urlopen(req,timeout=15) as r:
        body=r.read(MAX_BYTES); return r.status,dict(r.headers),body
def observe(url,keywords):
    status,headers,body=fetch(url); text=body.decode("utf-8","replace")
    return {"url":url,"status":status,"server":headers.get("Server"),
      "sha256":hashlib.sha256(body).hexdigest(),"fetched_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),
      "state":"matched" if any(k.lower() in text.lower() for k in keywords) else "observed",
      "keywords":[k for k in keywords if k.lower() in text.lower()],
      "cves":sorted(set(re.findall(r"CVE-\d{4}-\d+",text))),"verdict":None}
if __name__=="__main__":
    cfg=json.load(open(sys.argv[1])); 
    for url in sys.argv[2:]:
        print(json.dumps(observe(url,cfg["keywords"]))); time.sleep(DELAY)
