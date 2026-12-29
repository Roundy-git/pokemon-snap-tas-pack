import json,subprocess,sys,time,shutil,pickle
def launchj(j,to=110): return subprocess.Popen(env={**__import__('os').environ,'ARP_SKIP':'1'},args=['timeout',str(to),'xvfb-run','-a','python3','sqbot.py',json.dumps(j)],stdout=open(f"/tmp/w/{j['tag']}.txt",'w'),stderr=subprocess.STDOUT)
def runj(js,n=4,to=110):
    q=list(js); act=[]
    while q or act:
        act=[p for p in act if p.poll() is None]
        while q and len(act)<n: act.append(launchj(q.pop(0),to)); time.sleep(.3)
        time.sleep(.2)
    for j in js:
        print('==',j['tag'],' '.join(l.strip() for l in open(f"/tmp/w/{j['tag']}.txt") if 'throw' in l or 'Error' in l))
        try: L=pickle.load(open(f"/tmp/w/{j['tag']}.sq",'rb'))
        except Exception as ex: print('nolog',ex); continue
        last={}
        for r in L:
            for n_,p in r[2].items():
                if last.get(n_) not in(None,p[4]) and p[4] in(0x8017f710,0x800eafb0): print('   ',r[0],n_,'LANDED' if p[4]==0x8017f710 else 'WATER',[round(x) for x in p[:3]],'cart',[round(x) for x in r[1]])
                last[n_]=p[4]
