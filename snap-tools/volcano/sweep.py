import json,sys,subprocess,time
base=json.load(open('/tmp/w/u2.json')); P=[]; J=json.loads(sys.argv[1]); t0=time.time()  # list of overrides
import os
jobs=[dict(base,**j) for j in J]
while jobs or P:
    P=[p for p in P if p.poll() is None]
    while jobs and len(P)<4:
        j=jobs.pop(0); P.append(subprocess.Popen(['xvfb-run','-a','python3','pool.py',json.dumps(j)],stdout=open(f"/tmp/w/{j['tag']}.txt",'w'),stderr=subprocess.STDOUT)); time.sleep(.4)
    time.sleep(.2)
for j in J: print(j['tag'],[l.strip() for l in open(f"/tmp/w/{j['tag']}.txt") if l.startswith('(')])
print(round(time.time()-t0))
