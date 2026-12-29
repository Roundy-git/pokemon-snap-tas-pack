from feed import *
w=wb(open('st/w_p4.wb','rb').read()); w.nrand=0; r=pickle.load(open('rest_p4.p','rb')); L,z=steps(w,*r[1:4])
for l in (0,-1,1,-2,2):
    C.c_float.in_dll(VL,'LAGI').value=l; q=cpw(w)
    for t in range(18):
        if t==16 and l==0: print([(SN[v.st],round(v.at,1),round(v.x,1),round(v.z,1),v.yaw) for v in q.v])
        wstep(q,*L[t])
    print(l,[[round(p,1) for p in i.pos] for i in q.it if i.state==1][-1],'game [-260.4, 335.6, -930.4]')
