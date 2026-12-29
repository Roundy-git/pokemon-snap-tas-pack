import os,json,subprocess,time,pickle,sys
def go(js,script='lure.py',n=4,quiet=False):
    q=list(js);act=[]
    while q or act:
        act=[p for p in act if p.poll() is None]
        while q and len(act)<n: j=q.pop(0); act.append(subprocess.Popen(env={**os.environ,'ARP_SKIP':'1'},args=['timeout','80','xvfb-run','-a','python3',script,json.dumps(j)],stdout=open(f"/tmp/w/{j['tag']}.txt",'w'),stderr=subprocess.STDOUT)); time.sleep(.3)
        time.sleep(.2)
    for j in js:
        if quiet: break
        t=j['tag']; print('==',j); print(' '.join(l.strip() for l in open(f'/tmp/w/{t}.txt') if 'apple' in l or 'Err' in l))
        try: L=pickle.load(open(f'/tmp/w/{t}.sq','rb'))
        except Exception as x: print(x); continue
        for r in L[::j.get('pr',60)]+[L[-1]]: print('  ',r[0],[round(x) for x in r[1]],{n:[round(p[0]),round(p[2])] for n,p in sorted(r[2].items())},'apples',len(r[3]))
if __name__=='__main__':
    go([dict(tag='L1'),dict(tag='L2',step=400),dict(tag='L3',step=540,w=.7),dict(tag='L4',step=480,w=1.1,gap=20)])
