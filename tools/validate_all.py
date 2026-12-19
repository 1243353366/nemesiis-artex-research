#!/usr/bin/env python3
"""Fail loudly: unavailable validator != passed."""
import shutil,subprocess,sys
checks=[('python3',['python3','-m','py_compile']+__import__('glob').glob('/home/hatch/workspace/nemesiis-artex-research/tools/*.py')),
('node',['node','--version']),('gcc',['gcc','--version']),('perl',['perl','--version'])]
missing=['go','rustc','java','ruby','php','lua','Rscript','julia','dotnet','swift','kotlin','scala','oracle','pilot']
failed=[]
for name,cmd in checks:
 r=subprocess.run(cmd,capture_output=True,text=True)
 print(name,'PASS' if r.returncode==0 else 'FAIL',r.stderr[:200])
 if r.returncode: failed.append(name)
unavailable=[]
for m in missing:
 if not shutil.which(m): print(m,'UNAVAILABLE_NOT_PASSED'); unavailable.append(m)
print('UNAVAILABLE_COUNT',len(unavailable))
sys.exit(1 if failed else 0)
