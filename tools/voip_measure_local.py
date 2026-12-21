#!/usr/bin/env python3
"""PROTOTYPE/TODO: Own call metadata only."""
import json,statistics
def measure(samples,codec=None):
 return {"n":len(samples),"jitter_ms":statistics.pstdev(samples) if len(samples)>1 else 0,"mean_ms":statistics.mean(samples) if samples else 0,"codec":codec}
if __name__=="__main__": print(json.dumps(measure([])))
