from ft import *
import pickle
c=C3('cal',{1:(930,-220,260),2:(800,1380,75),3:(-200,2900,50,-.3,.55)})
for f,nm,nt,h3,sg,ns in (('t5','z1_2',2,16146,-1,(95,97)),('t8','z2_3',4,16151,1,(81,83)),('t9','z1_3',3,16144,1,(54,56))):
    P={k:v for k,v in pickle.load(open(f+'.ph','rb')).items() if k[0]==nm and k[1]==nt}; S=pickle.load(open('%s_w%d.p'%(f,nt),'rb'))
    for n in ns:
        for sx,sy in ((2200*sg,-800),(3400*sg,-1050)):
            xs,ex=prof(sx,n,80,12); ys,ey=prof(sy,n,60,3); r=shot(c,S,xs,ys,n); i=info4(r[4]) if r[4] else None; print(f,nt,'n',n,sx,sy,'T',r[0]-h3,'p%.4f'%r[1],i and (i[0],i[1],i[2]),'same frame as',[(k[3],k[4]) for k in P if i and info4(P[k])[0]==i[0]],flush=True)
c.e.close()
