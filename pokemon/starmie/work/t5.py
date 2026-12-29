from real import *
from B import ndraw,nth
def F(s): return ((s>>16)&0xffff)/65536.
def spin(s,q): a=nth(s,q+1); b=nth(a,1); return np.radians(2*F(a)+2),F(b)*2*np.pi
B={}
for w in range(4):
    for P,l in pickle.load(open('t4_%d.p'%w,'rb')).items():
        ex={}; pr=None
        for i,c,s in l:
            for k in(1,2,3):
                v=s.get((121,k))
                if v and v['fl']==0 and k not in ex:
                    h=[(q,z) for q in range(0,8) for z in(0,1) if abs((spin(pr,q)[1]+z*spin(pr,q)[0]-v['yaw']+3.14159)%6.28318-3.14159)<.002]; ex[k]=(c['T'],pr,v['yaw'],h)
            pr=c['seed']
        B[P]=ex
if __name__=='__main__':
    for P in sorted(B): print(P,[(k,B[P][k][0],B[P][k][3]) for k in(1,2,3)],ndraw(B[P][2][1],B[P][3][1]))
