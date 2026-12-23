#!/usr/bin/env python3
import glob,json,pathlib,subprocess,sys
root=pathlib.Path(__file__).resolve().parents[1];failed=[];REQ=('independence_group_id','evidence_grade','epistemic_bucket','verdict','fetched_utc','snapshot_sha256','alternatives_checked','drafted_by','verified_by')
for p in [root/'sources.json',*sorted((root/'fixtures').glob('*.json'))]:
 try:data=json.loads(p.read_text(encoding='utf-8'))
 except Exception as e:print(p.name,'JSON FAIL');failed.append(p.name);continue
 entries=data.get('entries',[]) if isinstance(data,dict) and 'entries' in data else data if isinstance(data,list) else [data]
 for e in entries:
  if not isinstance(e,dict) or any(k not in e for k in REQ) or e.get('evidence_grade') not in ('A','B','C','D','E'):print(p.name,'SCHEMA FAIL');failed.append(p.name)
 print(p.name,'JSON PASS')
r=subprocess.run([sys.executable,'-m','py_compile',*glob.glob(str(root/'tools/*.py')),*glob.glob(str(root/'offline/*.py')),*glob.glob(str(root/'honeypot-tarpit/app/*.py'))])
print('python','PASS' if r.returncode==0 else 'FAIL')
if r.returncode:failed.append('python')
try:
 r=subprocess.run([sys.executable,'-m','pytest','-q','tests','honeypot-tarpit/tests'],cwd=root,capture_output=True,text=True);print(r.stdout[-500:],r.stderr[-500:])
 if r.returncode:
  if 'No module named pytest' in r.stderr:print('pytest UNAVAILABLE_NOT_PASSED');failed.append('pytest-unavailable')
  else:failed.append('pytest')
 # pytest missing locally = UNAVAILABLE_NOT_PASSED warning, CI installs it
except Exception:print('pytest UNAVAILABLE_NOT_PASSED')
sys.exit(1 if failed else 0)
