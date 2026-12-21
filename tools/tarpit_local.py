#!/usr/bin/env python3
"""PROTOTYPE own-perimeter tarpit: bounded delay, canary alert, no reflection."""
import time
def respond(path="/canary",delay=2.0):
 delay=min(max(delay,0),5)
 if path.startswith("/canary"): time.sleep(delay); return {"status":200,"body":"slow canary","alert":True}
 return {"status":404,"body":"not found","alert":False}
if __name__=="__main__": print(respond(delay=0))
