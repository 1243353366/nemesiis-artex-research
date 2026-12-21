#!/usr/bin/env python3
"""Own-endpoint breadcrumb. Fail closed without DROSERA_SECRET."""
import hashlib,hmac,os,secrets,time
def _secret():
 s=os.environ.get("DROSERA_SECRET","")
 if not s.strip(): raise RuntimeError("DROSERA_SECRET unset")
 return s.encode()
def token(purpose,ttl=300):
 exp=int(time.time())+ttl; nonce=secrets.token_hex(8); msg=f"{purpose.strip()}.{exp}.{nonce}"
 return msg+"."+hmac.new(_secret(),msg.encode(),hashlib.sha256).hexdigest()
def verify(tok,purpose):
 try:
  p,exp,nonce,sig=tok.rsplit(".",3); msg=f"{p}.{exp}.{nonce}"
  return p==purpose.strip() and int(exp)>=time.time() and hmac.compare_digest(sig,hmac.new(_secret(),msg.encode(),hashlib.sha256).hexdigest())
 except Exception: return False
def classify(headers):
 h={str(k).lower():str(v).strip() for k,v in headers.items()}; p=h.get("x-agent-purpose","")
 return {"agent":bool(p),"token":token(p) if p else None}
if __name__=="__main__": print(classify({"X-Agent-Purpose":"test"}))
