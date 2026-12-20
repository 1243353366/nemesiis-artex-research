#!/usr/bin/env python3
"""Measure own call metadata locally: timing/jitter/codec if supplied. No provider CDR/IP access."""
import json,statistics
def measure(samples): return {"n":len(samples),"jitter_ms":statistics.pstdev(samples) if len(samples)>1 else 0}
if __name__=="__main__": print(json.dumps(measure([])))
