import sys,time,pickle; sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk','/mnt/project-files/pokemon/scyther/tools']
from biz import Biz
from base import cart
w=int(sys.argv[1]); secs=float(sys.argv[2]); e=Biz('sv%d'%w,secs=int(secs+60)); e.step(); t0=time.time(); v=w
OB=dict(A=0x8020e6b8,B=0x8020c838,C=0x8020a9e8)
def rd(o):
    ud=e.w(o+0x58); m=e.w(o+0x48); u=e.w(m+0x4C); return round(e.rf(ud+0xEC),4),round(e.rf(u+12)),e.w(ud+0x80)&0xffff
while time.time()-t0<secs:
    e.load('/srv/bz/w/bfR_b4.State'); e.step(); R=[]; k=0
    lead=5+3*(v%30); 
    for i in range(1700):
        b=''
        if i==lead: b='B'
        elif i>=lead+10 and (i-lead-10)%(17+v//30)==0: b='C_Right' if k%2 else 'C_Left'; k+=1
        e.step(b)
        if i%6==0:
            p=cart(e)[0]; bl=e.w(e.w(0x80366BAC)); a,bq,c=rd(OB['A']),rd(OB['B']),rd(OB['C']); R.append((i,round(p,4),a,bq,c))
            if bl!=4 or p>.36: break
    M=[r for r in R if .594<=r[2][0]<=.614 and .492<=r[3][0]<=.520]
    print(v,'end',R[-1][:2],'t%d'%(time.time()-t0),'MATCH %d %s %s'%(len(M),M[0],M[-1]) if M else '',flush=True)
    pickle.dump(R,open('/srv/bz/bfw/sv/%d.p'%v,'wb')); v+=4
e.close()
