import r1; from f2 import *
tag,S,Tph=sys.argv[1],sys.argv[2],float(sys.argv[3]); e=start('hs'+tag,S); e.watch=False
def seq(N,KF,W):
    lo(e,S); e.go()
    for n in range(N):
        e.go(('C_Left','C_Right')[n%2] if n<2*KF else ('C_Left' if n==2*KF or n%2 else 'C_Right'),2); e.go('',16)
    e.go('',W); t=T(e); e.go('C_Up',2); e.go('',30); s=e.st(); return t,round(s['z']+(Tph-s['T'])*4.145,1)
for a in sys.argv[4:]:
    N,KF,W=map(int,a.split(',')); print(S,N,KF,W,'T_U',*seq(N,KF,W),flush=True)
e.close()
