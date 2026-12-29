import pickle
D3=sorted(pickle.load(open('/srv/dt/st/odd3.p','rb')).values(),key=lambda v:v[2][1][3]); TK=[int(4979+2*(v[2][1][3]-10)) for v in D3]; k=TK.index(4983)
def sg(t):
    for f in ('odd','odd2','odd3'):
        for v in pickle.load(open('/srv/dt/st/%s.p'%f,'rb')).values():
            if round(v[2][0][3])==t: return v[2][0]
def mk(x,t=None): return dict(id=39,anim=x[0],spec=x[1],pose=x[2],time=float(x[3] if t is None else t),pos=tuple(x[4:7]),yaw=x[7])
def Q(t6,t5=43.5): return [mk(sg(54)),mk(D3[k][2][1],t5),mk(D3[k-1][2][2],t6)]
