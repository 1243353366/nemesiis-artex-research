#!/usr/bin/env python3
"""Local interpreter edge enumeration, ast only no eval/network."""
import ast
variants=["1_000","0x10","1e21","0.1+0.2","5.","1_0_0"]
for v in variants:
 try: print(v,ast.literal_eval(v))
 except Exception as e: print(v,type(e).__name__)
