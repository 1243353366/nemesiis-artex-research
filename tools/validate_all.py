#!/usr/bin/env python3
import datetime,glob,json,pathlib,re,subprocess,sys
root=pathlib.Path(__file__).resolve().parents[1];failed=[];REQ=('independence_group_id','evidence_grade','epistemic_bucket','verdict','fetched_utc','snapshot_sha256','alternatives_checked','drafted_by','verified_by')
for p in [root/'sources.json',*sorted((root/'fixtures').glob('*.json'))]:
 try:data=json.loads(p.read_text(encoding='utf-8'))
 except Exception:print(p.name,'JSON FAIL');failed.append(p.name);continue
 entries=data.get('entries',[]) if isinstance(data,dict) and 'entries' in data else data if isinstance(data,list) else [data]
 bad=False
 for e in entries:
  if not isinstance(e,dict) or any(k not in e for k in REQ) or e.get('evidence_grade') not in ('A','B','C','D','E') or e.get('epistemic_bucket') not in ('primary','secondary','hypothesized') or e.get('verdict') not in (None,'hypothesized','demonstrated','disputed','retracted') or not re.fullmatch(r'[0-9a-f]{64}',str(e.get('snapshot_sha256',''))):bad=True;continue
  try:
   dt=datetime.datetime.fromisoformat(str(e['fetched_utc']).replace('Z','+00:00'))
   if dt.tzinfo is None or dt.utcoffset()!=datetime.timedelta(0):bad=True
  except ValueError:bad=True
  if e.get('verdict')=='demonstrated':
   groups=e.get('independence_group_ids') or []
   if e.get('evidence_grade') not in ('A','B','C') or not isinstance(e.get('alternatives_checked'),list) or len(e['alternatives_checked'])<2 or e.get('drafted_by')==e.get('verified_by') or not (len(set(groups))>=2 or e.get('authoritative_own_breach_or_patch') is True):bad=True
 print(p.name,'SCHEMA FAIL' if bad else 'JSON PASS')
 if bad:failed.append(p.name)
r=subprocess.run([sys.executable,'-m','py_compile',*glob.glob(str(root/'tools/**/*.py'),recursive=True),*glob.glob(str(root/'offline/*.py')),*glob.glob(str(root/'honeypot-tarpit/app/*.py'))])
print('python','PASS' if r.returncode==0 else 'FAIL')
if r.returncode:failed.append('python')
try:
 r=subprocess.run([sys.executable,'-m','pytest','-q','tests','honeypot-tarpit/tests'],cwd=root,capture_output=True,text=True);print(r.stdout[-500:],r.stderr[-500:])
 if r.returncode:
  if 'No module named pytest' in r.stderr:print('pytest UNAVAILABLE_NOT_PASSED');failed.append('pytest-unavailable')
  else:failed.append('pytest')
except Exception:print('pytest UNAVAILABLE_NOT_PASSED');failed.append('pytest-unavailable')
sys.exit(1 if failed else 0)
