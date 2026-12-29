from ctl import *; import ctl; from nt import inv,fob,trace
k=int(sys.argv[1]); TC=eval(sys.argv[2])[k]; e=Biz('p%d'%k); e.load('/srv/bz/w/y3a_0.State'); n0=len(e.log)
C,F,_=trace(e,[(TC,'C_Right')],7480); S=st(e); print(k,TC,[c[:2] for c in C],F,S['T'],'%.4f'%(S['p']-6),S['bi'],[round(x) for x in S['eye']],[round(x,2) for x in view(S)],flush=True)
e.save('/srv/bz/w/y5_%d.State'%k); pickle.dump(e.log[n0:],open('y5_%d.p'%k,'wb'))
ctl.OB=[p['obj'] for p in pokes(e) if p['id']==147 and abs(p['P'][0]+5568.9)<2][0]
yw=lambda T: None if T<7480 else .53 if T<7598 else .53-.65*min(1,(T-7598)/80)
s=e.w(0x80040F40)
for Te in (7500,7520,7560,7600,7640,7680,7700,7720,7732,7740):
    L=drive(e,[],Te,yw,None,cap=60); S=st(e); s2=e.w(0x80040F40)
    print(k,S['T'],'p%.4f'%(S['p']-6),[round(x) for x in S['eye']],[round(x,2) for x in view(S)],'n',inv(s,s2),flush=True); s=s2
e.close()
