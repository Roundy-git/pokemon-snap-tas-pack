# real ride 2: S1 lured with 3 apples, last hit by one
from take2 import *
w=W3(); d=pickle.load(open('r1.rec','rb'))[2]; C.memmove(C.byref(w),d,len(d))
P=[]; z=cpw(w)
def go(kind,**k):
    global z
    b=thr(z,kind,cm=15,secs=5,wmin=0,**k); doact(z,b[1]); P.append(b[1]); print(b,show(z),flush=True)
print(show(w)); 
if __name__=='__main__':
    go(0xA3,tx=1000,tz=1250,wmax=20); run_=0
    for i in range(300):
        run(z,1)
    print(show(z))
