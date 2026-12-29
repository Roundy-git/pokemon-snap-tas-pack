# pa.py startworld tag secs init seed T0 : anneal lure+ball+place at photo time with the rough score, then real picture score
from ev import *
VL.panneal.restype=fl
if os.environ.get('MCAP'): C.c_float.in_dll(VL,'MCAP').value=float(os.environ['MCAP'])
if os.environ.get('MPEN'): C.c_float.in_dll(VL,'MPEN').value=float(os.environ['MPEN'])
if os.environ.get('HB'): C.c_float.in_dll(VL,'HB').value=float(os.environ['HB'])
def pan(w,R,ag,secs,seed,T,stall=9):
    A=(Act*20)(*[Act(*x) for x in R]); n=it(len(R)); g=fl(ag); ev=it(); s=VL.panneal(co.c,C.byref(w),A,C.byref(n),C.byref(g),C.c_double(secs),C.c_ulonglong(seed),fl(T),stall,C.byref(ev)); return s,[AT(A[i]) for i in range(n.value)],g.value,ev.value
def report(w,R,ag,tag=''):
    z=fin(w,R,ag); b=shot(z); print(tag,'REAL',b[0],'n',len(R),'ag',ag,'m %.4f'%z.c.m,'step',z.step,'nr',z.nrand,sd(b[3]),dsc(z),flush=True); return b[0]
if __name__=='__main__':
    s,tag,secs,init,seed,T=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4],int(sys.argv[5]),float(sys.argv[6]); w=ldb(open(s,'rb').read()); w.nrand=0; w.step=0; I=pickle.load(open(init%seed if '%' in init else init,'rb')); R,ag=I[1],I[2]; VL.prox.restype=fl; O=[]; z=fin(w,R,ag); print('start prox',VL.prox(C.byref(z)),end=' '); report(w,R,ag)
    for r in range(3):
        o=pan(w,R,ag,secs/3,seed*100+r+int(time.time())%1000*1000,T*(1,.5,.25)[r],15); R,ag=o[1],o[2]; print(seed,'prox',round(o[0]),'ev',o[3],end=' '); v=report(w,R,ag); O.append((v,R,ag))
    pickle.dump(max(O,key=lambda q:q[0]),open('pa_%s_%d.p'%(tag,seed),'wb')); pickle.dump(O[-1],open('pl_%s_%d.p'%(tag,seed),'wb'))
