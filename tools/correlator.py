#!/usr/bin/env python3
"""Offline fixture correlator. No network, no probing, verdict always null."""
import json,sys,hashlib
def load(p):
 with open(p,encoding='utf-8') as f: return json.load(f)
def correlate(items):
 groups={}
 for it in items:
  key=it.get('independence_group') or 'unknown'
  groups.setdefault(key,[]).append(it)
 return {"verdict":None,"independence_groups":len(groups),
  "supporting":[i for i in items if i.get('stance')=='supporting'],
  "contradicting":[i for i in items if i.get('stance')=='contradicting'],
  "unknown":[i for i in items if i.get('stance') not in ('supporting','contradicting')],
  "hash":hashlib.sha256(json.dumps(items,sort_keys=True).encode()).hexdigest()}
if __name__=='__main__':
 data=load(sys.argv[1]) if len(sys.argv)>1 else []
 if not isinstance(data,list): raise SystemExit('root JSON must be list')
 print(json.dumps(correlate(data),indent=2))
