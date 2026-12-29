from drv import *
def play(tag,st,inp,plan,secs,tot,hot=30,lt=None):
    t0=time.time(); P=L(tag,st,tot+90); P.inp=list(pickle.load(open(inp,'rb'))) if isinstance(inp,str) else list(inp); P.lt=lt or P.T()-60; i=0; R=None
    while plan and time.time()-t0<tot:
        a=plan[0]; q=capS(P); aa=arr([a]); 
        if i==0 and 's2' in st:
            q=load('s2.p')
        AN.dothr(vp(q),aa.ctypes.data_as(dp)); throwx(P,a,tag,tries=3); c=capS(P); cr.run(q,P.T()-int(q[0]['T']))
        print('   p err %.4f'%(gp(P)-q[0]['p']),'crowd err',cmpS(c,q),'exact rest of plan: %.0f'%final(c,plan[1:])[0],'%.0fs'%(time.time()-t0),flush=True)
        i+=1; P.e.save('/srv/bz/w/%s_%d.State'%(tag,i)); rest=plan[1:]; R=multi(c,[rest],secs,4,hot,int(time.time())%100000,P.lt+47)
        for r in R[:2]: print('  C%.0f'%r[3],desc(r),flush=True)
        if R[0][0]: plan=list(R[0][1])
        else: plan=rest
        pickle.dump((list(P.inp),P.lt,plan,R,c.tobytes()),open('%s_%d.p'%(tag,i),'wb'))
    print('%.0fs'%(time.time()-t0)); P.e.close(); return R
if __name__=='__main__':
    pl=distinct(pickle.load(open(sys.argv[2],'rb')),9)[int(sys.argv[3])]; print(desc(pl)); play(sys.argv[1],'/srv/bz/w/s2.State','s2.inp',list(pl[1]),float(sys.argv[4]),float(sys.argv[5]))
