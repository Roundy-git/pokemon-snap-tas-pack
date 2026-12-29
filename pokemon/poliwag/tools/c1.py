from lib import *
k=int(sys.argv[1]); e=open_('c1%d'%k); t0=time.time()
G=[(n,x) for n in (6,12,18,24) for x in (0,)]+[(12,30),(12,-30)]
for n,x in G[k::3]:
    e.load(W+'R1.State')
    def st(*a): e.step(*a)
    for i in range(24-n): st('R')
    for i in range(n): st('R',x,70)
    st('R B',x,70); h=None; T0=T(e); c0=cart(e); A,E=c0['at'],c0['eye']; tr=[]
    for i in range(75):
        st('R',0,0)
        it=items(e)
        if it: tr.append((T(e),it[-1]['st'],[round(v) for v in it[-1]['p']]))
        if len(mons(e))>4 or e.w(0x802E28AC)>>16: print('CALL',T(e))
    c=cart(e)
    print(n,x,'thr',T0,'p %.3f lat %.3f yaw %.3f pit %.3f'%(c0['p'],c0['lat'],math.atan2(A[0]-E[0],A[2]-E[2]),math.asin((A[1]-E[1])/20)),tr[::8],tr[-1:],'end %d p%.3f lat %.3f'%(c['T'],c['p'],c['lat']),flush=True)
e.close()
