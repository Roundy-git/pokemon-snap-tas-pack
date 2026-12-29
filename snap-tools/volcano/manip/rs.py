import json,sys,subprocess,time,os,pickle
os.makedirs('/tmp/w/rt',exist_ok=True)
def runs(J,prog='rt.py'):
    jobs=list(J); P=[]
    while jobs or P:
        P=[p for p in P if p.poll() is None]
        while jobs and len(P)<4: P.append(subprocess.Popen(['timeout','60','xvfb-run','-a','python3',prog,json.dumps(jobs.pop(0))],stdout=subprocess.DEVNULL,stderr=subprocess.STDOUT)); time.sleep(.3)
        time.sleep(.1)
    return [pickle.load(open(f"/tmp/w/rt/{j['tag']}.p",'rb')) if os.path.exists(f"/tmp/w/rt/{j['tag']}.p") else None for j in J]
