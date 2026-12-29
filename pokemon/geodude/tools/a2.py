from gb import *
e=Biz('a2'+sys.argv[1],secs=100); t=time.time(); e.step()
TR=dict(none=[],cr=[(5,'C_Right')],cr2=[(5,'C_Right'),(40,'C_Right')],cl=[(5,'C_Left')],cd=[(5,'C_Down')])
for nm in sys.argv[2].split(','):
    e.load('/srv/bz/w/V80.State'); e.c={}; print(nm)
    for i in range(420):
        b=''
        for f,k in TR[nm]:
            if f<=i<f+3: b=k
        e.step(b)
        if i%35==0: c=cart(e); a=ang(e); print('  ',i,T(e),round(c[1],4),round(c[2],3),round(a[0],2),round(a[1],2),[round(v) for v in a[2]],[round(g['p'][0]) for g in geos(e)],flush=True)
        if cart(e)[1]>.96 or time.time()-t>85: break
e.close()
