import sys,subprocess,time,os
Q=[d for d in range(int(sys.argv[1]),int(sys.argv[2])) if not os.path.exists(f'/tmp/w/L{d}.np')]; P=[]
while Q or P:
    P=[p for p in P if p.poll() is None]
    while Q and len(P)<4: P.append(subprocess.Popen(['timeout','150','xvfb-run','-a','python3','manL.py',str(Q.pop(0))],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)); time.sleep(.4)
    time.sleep(.2)
