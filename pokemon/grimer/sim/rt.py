from p6 import *
g=GW(*GO[3][:3],BOX[3],yaw=GO[3][3:])
def W(q,ch,n=144): k,v=g.walk(q,ch,n); return k,tuple(float(a) for a in v)
def key(q): return (round(q[0]/6),round(q[1]/6),round((q[2]%6.2832)/.1))
def graph(q0,D):
    seen={key(q0):(0,(),q0)}; lev=[(q0,())]; out={}
    for d in range(1,D+1):
        nx=[]
        for q,h in lev:
            for ch in range(3):
                full,v=W(q,ch); L=[]
                for k in range(4,min(full,144)+1,4):
                    u=W(q,ch,k)[1]; f=F3(*u)
                    if f>-75: L.append((k,round(f),u))
                if L:
                    b=max(L,key=lambda a:a[1]); kk=(key(q),ch)
                    if kk not in out: out[kk]=(d,h+(ch,),b[1],(L[0][0],L[-1][0]),[round(a,2) for a in b[2]],[round(a,2) for a in q],round(sum(a[1] for a in L)/len(L)))
                if key(v) not in seen: seen[key(v)]=(d,h+(ch,),v); nx.append((v,h+(ch,)))
        lev=nx; print('depth',d,'new poses',len(nx))
    return out
_G={}
def graph_q(q,D):
    k=(round(q[0]),round(q[1]),round(q[2],2))
    if k not in _G:
        import io,contextlib
        with contextlib.redirect_stdout(io.StringIO()): _G[k]=list(graph(q,D).values())
    return _G[k]
if __name__=='__main__':
    for nm,q0 in(('A',(-175.6680908203125,2976.8504638671875,5.8346452713012695)),('B',(-153.06097412109375,2935.07763671875,1.5508232116699219))):
        o=graph(q0,7); print(nm,len(o))
        for v in sorted(o.values(),key=lambda v:v[0]*9-v[2]-min(40,1.2*(v[3][1]-v[3][0])))[:14]: print('  ',v)
