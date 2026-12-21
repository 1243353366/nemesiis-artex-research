#!/usr/bin/env python3
"""Core checks fail; optional compilers warn UNAVAILABLE_NOT_PASSED."""
import glob,json,pathlib,shutil,subprocess,sys
root=pathlib.Path(__file__).resolve().parents[1];failed=[]
for p in [root/'sources.json',*sorted((root/'fixtures').glob('*.json'))]:
 try: json.loads(p.read_text(encoding='utf-8'));print(p.name,'JSON PASS')
 except Exception as e: print(p.name,'JSON FAIL',type(e).__name__);failed.append(p.name)
r=subprocess.run([sys.executable,'-m','py_compile',*glob.glob(str(root/'tools/*.py')),*glob.glob(str(root/'offline/*.py'))],capture_output=True,text=True)
# fixture schema
for p in sorted((root/'fixtures').glob('*.json')):
 data=json.loads(p.read_text(encoding='utf-8')); entries=data if isinstance(data,list) else [data]
 for e in entries:
  missing=[k for k in ('independence_group_id','evidence_grade','epistemic_bucket','verdict','fetched_utc','snapshot_sha256','alternatives_checked','drafted_by','verified_by') if k not in e]
  if missing: print(p.name,'SCHEMA FAIL',missing);failed.append(p.name)
print('python','PASS' if r.returncode==0 else 'FAIL')
if r.returncode: failed.append('python')
for m in ['go','rustc','java','ruby','php','lua','Rscript','julia','dotnet','swift','kotlin','scala']:
 if not shutil.which(m): print(m,'UNAVAILABLE_NOT_PASSED (warning)')
sys.exit(1 if failed else 0)
