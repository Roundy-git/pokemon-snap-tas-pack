from aims import *
w=ldb(open('st/e_6.wb','rb').read()); w.nrand=0
for p in ([0,1,0,0,0,0,0,0,0,13,0,0,0,48],[0,0,0,0,0,0,0,0,0,13,0,0,0,48]):
    S=seqs(p,3); H=runs(w,S); print(len(S),[(i,round(z.c.m,4),z.c.di,z.c.turn,z.c.zoom,round(z.c.yaw,2),round(z.c.pitch,2),round(z.c.ay,2)) for i,z in enumerate(H) if i%4==0 or i>43]); z=H[-1]; e=tuple(z.c.eye); print(angles(e,tuple(z.c.at)),shot(z)[:3],dsc(z),[sc(h).total for h in H[-4:]])
