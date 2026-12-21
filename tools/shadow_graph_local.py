#!/usr/bin/env python3
"""PROTOTYPE/TODO: Local-only graph counts, deduped/validated."""
import json,collections
def graph(nodes,edges):
 nodes=list(dict.fromkeys(map(str,nodes))); edges=list(dict.fromkeys((str(a),str(b)) for a,b in edges))
 return {"nodes":len(nodes),"edges":len(edges),"degree":dict(collections.Counter([e[0] for e in edges]+[e[1] for e in edges]))}
if __name__=="__main__": print(json.dumps(graph(["self"],[])))
