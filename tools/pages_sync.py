"""Pages drift crawler: check head vs live markers, backup snapshot.
Author credit stays Aadi's; pushes still receipted, never silent."""
import hashlib,json,subprocess,time,urllib.request,pathlib
REPO="https://github.com/1243353366/nemesiis-artex-research"
PAGES="https://1243353366.github.io/nemesiis-artex-research/"
def head():
    return subprocess.check_output(["git","ls-remote",REPO,"HEAD"],text=True).split()[0]
def fetch(url):
    with urllib.request.urlopen(url,timeout=20) as r: return r.read()
def check(markers):
    body=fetch(PAGES); text=body.decode("utf-8","replace")
    rec={"utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),"head":head(),
         "pages_sha256":hashlib.sha256(body).hexdigest(),
         "markers":{m:(m in text) for m in markers},
         "synced":all(m in text for m in markers)}
    out=pathlib.Path.home()/"workspace/pages-sync/backup.jsonl"
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open("a") as f: f.write(json.dumps(rec)+"\n")
    return rec
if __name__=="__main__":
    import sys; print(json.dumps(check(sys.argv[1:] or ["Orlando Health Dec 26"])))
