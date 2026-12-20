#!/usr/bin/env python3
"""Local interpreter edge-case enumeration only. No network/Tor."""
import ast
variants=["1_000","0x1p4","1e21","0.1+0.2"]
for v in variants:
 try: print(v,eval(v,{"__builtins__":{}}))
 except Exception as e: print(v,type(e).__name__)
