import math,pickle
PT=pickle.load(open('/tmp/w/cpath_v600.p','rb'))
from lt import *
ST0=sys.argv[4] if len(sys.argv)>4 else 'q109.st'; tag,thr,lead=sys.argv[1],int(sys.argv[2]),float(sys.argv[3])
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64',tag); shutil.copy('/tmp/w/'+ST0,e.R+'state/'); B=T2(e); log=[]; ev=[]; t0=time.time(); prev={}; seen={}
def cb(e):
    if e.f==2: e.load(ST0)
    if e.f<8: return
    S=lsnap(e); b=0; ps=S['p']
    for i in ps:
        if i not in seen: seen[i]=e.f; ev.append((e.f,'see',i,[round(x) for x in ps[i]['P']]))
    c=ps.get(5)
    if c and 6 not in ps and thr-40<=e.f<thr+4:
        P=c['P']; q=PT[thr][1]; tf=12
        for _ in range(6): w=PT[min(130,int(thr+tf+lead))][5]; tf=math.hypot(w[0]-q[0],w[2]-q[2])/42
        r=B.solve(S,[w[0],w[1]+60,w[2]])
        if r:
            b,ey,ep=B.track(S,*r)
            if e.f>=thr: b|=0x40
            if e.f==thr: ev.append((e.f,'throw',[round(x) for x in P],round(ey,3),round(ep,3)))
        elif e.f==thr: ev.append((e.f,'no range',[round(x) for x in P],[round(x) for x in q]))
    e.btn.value=b
    if c: log.append((e.f,[round(x) for x in c['P']],hex(c['an'])))
    if 6 in ps and e.f==seen[6]+4: e.save('czout_%s.st'%tag); ev.append((e.f,'saved',[round(x) for x in S['eye']]))
    if e.f==600 and ST0=='q109.st' and tag=='m0': e.save('v600.st')
    if e.f>thr+230 or 6 in ps and e.f>seen[6]+8: e.stop()
e.run(cb); print(tag,ev,round(time.time()-t0,1)); print([l for l in log if thr+5<l[0]<thr+90][::8])
