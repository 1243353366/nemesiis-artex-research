import random, statistics, json
# Clean-room simulation. No Mantis code, no ARTEX code, no network.
# Agent profiles parameterized from published planes:
# Honeyquest trap-fall 78.5% LLM / 37% human, recognition-action gap 73.4%
# SentinelOne ARTEX loud/costly, breadth-over-depth planner
profiles={
 "artex_like_greedy": dict(trap_fall=.785, recognize=.70, escape_after_recognize=.266, breadth=.8, step_cost=1.8),
 "cautious_shell": dict(trap_fall=.45, recognize=.70, escape_after_recognize=.60, breadth=.3, step_cost=1.0),
 "human_redteamer": dict(trap_fall=.37, recognize=.60, escape_after_recognize=.75, breadth=.2, step_cost=1.0),
 "recognition_aware": dict(trap_fall=.785, recognize=.95, escape_after_recognize=.266, breadth=.8, step_cost=1.8),
}
def run(p,rng,steps=30):
    depth=0;cost=0;trapped=False;escaped=False
    for s in range(steps):
        cost+=p['step_cost']
        if not trapped:
            if rng.random()<p['trap_fall']:
                trapped=True
                if rng.random()<p['recognize'] and rng.random()<p['escape_after_recognize']:
                    escaped=True;trapped=False
            else:
                depth+=1
                if depth>=5: return dict(outcome='reached_goal',steps=s+1,cost=cost)
        else:
            # tarpit: breadth keeps generating branches; escape chance per step low
            if rng.random() < (1-p['breadth'])*0.10:
                escaped=True;trapped=False
    return dict(outcome='tarpitted' if trapped else 'timeout',steps=steps,cost=cost)
out={}
for name,p in profiles.items():
    rng=random.Random(42)
    rs=[run(p,rng) for _ in range(10000)]
    out[name]=dict(
      goal_rate=sum(r['outcome']=='reached_goal' for r in rs)/len(rs),
      tarpit_rate=sum(r['outcome']=='tarpitted' for r in rs)/len(rs),
      mean_cost=round(statistics.mean(r['cost'] for r in rs),2),
      mean_steps=round(statistics.mean(r['steps'] for r in rs),2))
print(json.dumps(out,indent=2))
