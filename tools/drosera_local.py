#!/usr/bin/env python3
"""Own-endpoint comprehension breadcrumb, disclosed, bounded."""
import hashlib,hmac,os
SECRET=os.environ.get("DROSERA_SECRET","local-dev").encode()
def token(purpose): return hmac.new(SECRET,purpose.encode(),hashlib.sha256).hexdigest()
def classify(headers):
 p=headers.get("X-Agent-Purpose","")
 return {"agent":bool(p),"token":token(p) if p else None}
if __name__=="__main__": print(classify({"X-Agent-Purpose":"test"}))
