from B import *
# rd.py mode : log ride from K0
md=sys.argv[1]; e=Biz('rd'+md,secs=100); e.step(); e.load('/srv/st/K0.State'); e.c={}; R=[]; sp={}; t0=time.time(); inp=[]
for f in range(640):
    c=cart(e); P=pokes(e,(90,603,79,80)); R.append((f,c,P))
    for m in P:
        if m['id']==90 and not m['fl']&1 and m['o'] not in sp: sp[m['o']]=(f,c['T'],round(c['blk']+c['p'],4),round(c['lat'],3),[round(v) for v in c['eye']],round(m['x']),round(m['z']),round(m['yaw'],3),m['at']); print(md,sp[m['o']],flush=True)
    b='R'
    if md=='L' and f in(0,):b='R C_Left'
    if md=='Rt' and f in(0,):b='R C_Right'
    if md=='N' and f>120: b=''
    e.step(b)
    if time.time()-t0>70 or c['blk']+c['p']>2.75: break
print(md,f,R[-1][1]); pickle.dump(R,open('rd_%s.p'%md,'wb')); e.close()
