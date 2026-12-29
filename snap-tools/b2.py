from bot import *
OFF=float(sys.argv[1]); DY=float(sys.argv[2])
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); b=T2(e); st={'last':-99}
def cb(e):
    if e.f==5: e.load('beach4.st')
    if e.f<9: return
    S=snap(e); by={hex(q['obj'])[-5:]:q for q in S['p']}; ma=by.get('28d80'); mb=by.get('2a910'); v=0
    if mb and mb['flags']==0 and 'end' not in st:
        print('MB out',e.f,round(S['T']),S['eye'],mb['P']); e.save(f'mb_{sys.argv[3]}.st'); st['end']=e.f; st['last']=1e9
    if 'end' in st and e.f>st['end']+40 or e.f>240: e.stop(); return
    if ma and ma['P'] and st['last']<1e8:
        P=ma['P']; r=b.solve(S,(P[0],P[1]+DY,P[2]))
        if r:
            v,ey,ep=b.track(S,r[0],r[1]+OFF)
            if e.f-st['last']>24 and abs(ey)<.03 and abs(ep)<.03: v|=B; st['last']=e.f; print('throw',e.f,round(ey,3),round(ep,3))
        if e.f%2==0 and items(e): print(e.f,round(S['T']),'eye',[round(x) for x in S['eye']],'MA',[round(x) for x in P],hex(ma['ud'][32]),'items',items(e))
    e.btn.value=v
e.run(cb)
