from geo2 import *
for o,t in T.items():
    n={'L':0,'F':0}; tot=0; ex=[]
    for f,p in list(t.items())[::4]:
        for k in range(0,380,5):
            for cp in(0,.25,.5,.75,1):
                c=cart(k/200,cp); d=math.hypot(p[0]-c[0],p[2]-c[2])
                if not 210<d<1900: continue
                tot+=1; yw=math.atan2(p[0]-c[0],p[2]-c[2]); l=launch(p[0]-50*math.sin(yw),p[1],p[2]-50*math.cos(yw),yw); r=region(l)
                if r:
                    n[r[-1]]+=1
                    if r[-1]=='F' and len(ex)<9999: ex.append((f-min(t),k/200,cp,round(d),round(l[0]),round(l[2])))
    far=[e for e in ex if e[4]<-1000 or e[5]>5000]; print(o,n,'real right/far bank:',len(far),'of first',len(ex),'spots:',sorted({(e[4]//100,e[5]//100) for e in far})[:12])
