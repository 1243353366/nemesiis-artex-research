#!/usr/bin/env python3
"""PROTOTYPE/TODO: Local ast literal enumeration; no eval/network."""
import ast
def main():
 for v in ["1_000","0x10","1e21","5.","1_0_0"]:
  try: print(v,ast.literal_eval(v))
  except Exception as e: print(v,type(e).__name__)
if __name__=="__main__": main()
