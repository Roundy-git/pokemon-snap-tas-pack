from photo import *
tag,I=sys.argv[1],int(sys.argv[2]); r=pickle.load(open('%s_%d.p'%(tag,I),'rb')); s=np.frombuffer(r[4],cr.SM).copy(); f=final(s,[]); Tp,pp,o,M,E=f[2]; print('sim',round(f[0]),Tp,round(pp,5),np.round(E,1))
for m in M: print('  sim',np.round(m[:4],1),m[4],round(m[5],1))
P=L('dg','/srv/bz/w/%s_%d.State'%(tag,I),60); P.inp=list(r[0]); P.lt=r[1]; q=s.copy(); AN.setph(ct.c_double(o[1]),8)
prep(P,o[1],o[2],Tp-24)
while P.T()<Tp+3:
    P.step('Z')
    if P.done or P.frz:
        c=capS(P)
        if abs(int(c[0]['T'])-Tp)<=2:
            M2=mons(c[0]); print('real T',int(c[0]['T']),'p %.5f'%c[0]['p'],'eye',np.round(P.pe[0],1),'apples',[np.round(a['p'],0).tolist() for a in c[0]['a'][:c[0]['na']]])
            for m in M2: print('     ',np.round(m[:4],1),m[4],round(m[5],1))
P.e.close()
