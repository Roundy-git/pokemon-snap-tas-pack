from rd import *; from m import *
# args: tag  list of "Ta:d:c:K3" 
tag=sys.argv[1]; e=Biz(tag,secs=112); t0=time.time(); out=[]
for a in sys.argv[2:]:
    Ta,d,c,K=map(int,a.split(':')); e.load('/srv/bz/w/j6480.State'); e.c={}
    ev=[(6500,'C_Down'),(6560,'C_Down'),(K,'C_Down'),(c,'C_Left'),(c+16,'C_Left')]
    if d: ev+=[(Ta,'C_Left'),(Ta+d,'C_Right')]
    L=ride(e,ev,7530,jl=1); w=[None,None]
    for S in L:
        for i in(0,1):
            j=S['j'][-2+i]
            if w[i] is None and j[3]==0x9b160: w[i]=S['T']
    out.append((a,L)); print(a,'wake',w,[(S['T'],round(S['p']-3,4),round(S['eye'][1]-Y(S['p']-3),1),[j[1] for j in S['j'][-2:]]) for S in L if S["T"]>=7510][::1],round(time.time()-t0),flush=True)
e.close(); pickle.dump(out,open('/srv/bz/j/%s.p'%tag,'wb'))
