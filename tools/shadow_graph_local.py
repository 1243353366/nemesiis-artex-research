#!/usr/bin/env python3
"""Local-only own-device shadow graph counts. No publishing others."""
import json,collections
def graph(nodes,edges):
 return {"nodes":len(nodes),"edges":len(edges),"degree":dict(collections.Counter([e[0] for e in edges]+[e[1] for e in edges]))}
if __name__=="__main__": print(json.dumps(graph(["self"],[])))
