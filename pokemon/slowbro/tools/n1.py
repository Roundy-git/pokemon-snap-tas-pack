from r4 import *; import r4,pickle,time
O=list(IN)
def setp(L,t,X,Y,N,A=True):
    for k in range(t-N,t): L[k]=(L[k][0],X,Y)
    if A: L[t]=((L[t][0]+' A').strip(),)+L[t][1:]
def mkn(bk=(-40,-128,24),mn=(0,-100,24),wait=34,last=(-60,30,6),dT=0,dM=0,cut=66,pre=0,py=-100,px=0,dA=0,k1=0,a2=None,k1x=0,a2s=4609):
    L=list(O)
    for d in (4255,4257): L[d]=('',)+L[d][1:]
    for d in range(4224,4229): L[d]=('',0,0)
    L=L[:4229]+L[4295:]
    setp(L,4218+dT,*bk); setp(L,4271+dM,*mn)
    L=L[:4211]+[('',px,py)]*pre+L[4211:]
    if pre and bk[0]*0+1:
        for k in range(4211-3,4211): L[k]=(L[k][0],px,py)
    wait=wait-pre
    p=4475-66+pre; L=L[:p]+[('',0,0)]*wait+L[p:]; s=wait+pre-66
    for k in range(4570,4570+k1): L[k+s]=(L[k+s][0],k1x,-128)
    if k1<=0:
        for k in range(4570+k1,4570): L[k+s]=(L[k+s][0],0,0)
        if k1x:
            for k in range(4560,4570+k1): L[k+s]=(L[k+s][0],k1x,-128)
    if a2:
        for k in range(a2s,4617): L[k+s]=(L[k+s][0],)+a2
    if dA: L[4619+s]=O[4619][:0]+('',0,0); L[4619+s+dA]=((L[4619+s+dA][0]+' A').strip(),)+L[4619+s+dA][1:]
    if last: setp(L,4678+s,*last,A=False)
    return L,s
def go2(g,L,end,st='pl_4200',s0=4200,**k): r4.IN[:]=L; return run(g,(st,s0),{},{},end,**k)
def show(o,who): return [x[0:1]+x[2:] for x in o if x[1]==who]
if __name__=='__main__':
    tag=sys.argv[1]; J=eval(sys.argv[2]); g=H(tag); t0=time.time(); R=[]
    for kw in J:
        if time.time()-t0>50: print('skip',kw); continue
        L,s=mkn(**kw); o,p=go2(g,L,int(os.environ.get('END',4912+s)),trace=False)
        print(kw,s,'M',show(o,'main')[-4:],'\n    B',show(o,'back'),o[-1],'',flush=True); R.append((kw,o,p)); pickle.dump(R,open('n1_%s.p'%tag,'wb'))
    g.e.close()
