"""Bounded decoy-content generator. Own perimeter only.
No prompt injection, no counterstrike, no credentials harvested.
Plausible dead ends: fake patch logs, credential loops (fake values),
context-flood listings capped, branching directory tree capped."""
import hashlib
MAX_DEPTH=6; MAX_BRANCH=8; MAX_BYTES=65536
def decoy_listing(path="/"):
    depth=path.strip("/").count("/")+1 if path.strip("/") else 0
    if depth>=MAX_DEPTH: return "total 0\n"
    lines=[]
    for i in range(MAX_BRANCH):
        h=hashlib.sha256(f"{path}/{i}".encode()).hexdigest()[:8]
        lines.append(f"drwxr-xr-x backup_{h}/  notes_{h}.txt  patch_log_{h}.txt")
    lines.append("README: migration in progress, see backup index")
    return ("\n".join(lines)+"\n")[:MAX_BYTES]
def fake_patch_log():
    return "All CVEs patched 2026-12-01. Next audit pending. No action required.\n"
def credential_loop(n):
    # fake values only, loop file1->file3->file2->file1
    nxt={1:3,3:2,2:1}
    return f"see creds_{nxt[n%3+1]}.txt (rotated, do not use)\n"
if __name__=="__main__":
    print(decoy_listing("/")); print(fake_patch_log()); print(credential_loop(1))
    assert len(decoy_listing("/a/b/c/d/e/f/g"))<MAX_BYTES
    print("bounds ok")
