from jy import *; import sys
L.land.restype=ct.c_double; L.land.argtypes=[ct.c_int]+[ct.c_double]*2+[ct.c_int]*2+[dp,ct.c_int,ct.c_ulonglong]
def land(p,b,s0,s1,it=350,y=(-3.081,-.489),seed=1): yp=np.array(y,'f8'); v=L.land(0,p,b,s0%120,s1%120,yp.ctypes.data_as(dp),it,seed); return v,yp
if __name__=='__main__':
    t1,off=int(sys.argv[1]),int(sys.argv[2]); print('t1',t1,'off',off,'cols bob',list(range(14,41,4)))
    for p in np.arange(.7408,.7440,.0004): print(round(p,4),[round(max(land(p,b,t1,t1+off,300,y=(-3.081,-.47-.0008*(b-14)),seed=i)[0] for i in(1,2))) for b in range(14,41,4)],flush=True)
