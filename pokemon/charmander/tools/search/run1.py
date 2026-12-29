from drv import *
def main(tag,st,inp,planf,k=0,secs=20,tot=280):
    t0=time.time(); P=L(tag,st,tot+60); P.inp=list(pickle.load(open(inp,'rb'))) if inp else []; P.lt=P.T()-60
    pl=distinct(pickle.load(open(planf,'rb')),k+1)[k]; plan=list(pl[1]); print('start T',P.T(),desc(pl)); i=0
    while plan and time.time()-t0<tot:
        s0=capS(P); T0=P.T(); a=plan[0]; throw(P,a); P.step(); c=capS(P)
        q=s0.copy(); cr.run(q,int(a[0])-T0); tr=track(T0,gp(P)); E=np.array(P.pe[0]); cr.run(q,P.T()-int(q[0]['T'])); print('   crowd err',cmpS(c,q))
        i+=1; P.e.save('/srv/bz/w/%s_%d.State'%(tag,i)); pickle.dump((P.inp,P.lt,plan[1:]),open('%s_%d.p'%(tag,i),'wb')); rest=plan[1:]
        R=replan(P,rest,secs,4,40,i*100)
        for r in R[:2]: print('  C%.0f'%r[3],desc(r) if r[0] else r[:2],flush=True)
        if R[0][0]: plan=list(R[0][1])
        if not rest and not R[0][0]: break
        plan=[p for p in plan if p[0]>P.T()]
        pickle.dump((P.inp,P.lt,plan,R),open('%s_%d.p'%(tag,i),'wb'))
        if R[0][0]>0 and len(plan)==0: break
    P.show(); print('%.0fs'%(time.time()-t0)); P.e.close()
main(sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],int(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7]))
