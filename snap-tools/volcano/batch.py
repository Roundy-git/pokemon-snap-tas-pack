import sys,json,subprocess,time
# lines of json jobs, 4 at a time, staggered
J=[json.loads(l) for l in open(sys.argv[1]) if l.strip()]; P=[]; t0=time.time()
while J or P:
    P=[p for p in P if p.poll() is None]
    while J and len(P)<4:
        P.append(subprocess.Popen(['xvfb-run','-a','python3','vol.py',json.dumps(J.pop(0))],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)); time.sleep(.5)
    time.sleep(.2)
print('batch',round(time.time()-t0))
