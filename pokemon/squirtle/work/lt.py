from raq import *
VL.vfr.restype=fl; w=ldb(open('st/pa.wb','rb').read()); w.nrand=0; w.near=1e9; w.step=0
z=cpw(w); a=Act(0,0,0,0,0,0,0); t=time.time(); print('freeze',VL.frz(co.c,C.byref(z),C.byref(a),900),z.step,z.nrand,dsc(z))
o=(fl*(9*41))(); ow=(W3*40)(); t=time.time(); n=VL.lure(co.c,C.byref(z),C.c_double(10),1,fl(1.17),0,None,o,ow,40); print(n,'tries',o[360],time.time()-t)
for j in sorted(range(n),key=lambda j:-o[9*j])[:6]: print([round(x) for x in o[9*j:9*j+9]],ow[j].step,dsc(ow[j]))
