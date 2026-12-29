import sys; sys.argv=['x','q','102','[]']
exec(open('s4.py').read().split("if __name__")[0])
E1,PV=pickle.load(open('e1.p','rb'))[103]
def simA(yw,el,T1,Tend=100,sub=0):
    y=hv; dip=[]; q=E1.copy(); v=50*np.array([math.cos(el)*math.sin(yw),math.sin(el),math.cos(el)*math.cos(yw)])+PV; H=[]; cy=hv+bsim.CO; R=bsim.R
    def dep(T): return sum(4.95*(n if n<=7 else 14-n) for n in [T-h for h in H] if 0<n<14)
    for T in range(1,Tend):
        c=np.array([bsim.X0,cy,bsim.Z0]); cy=hv-dep(T)+bsim.CO; w=v*.5; sp=np.linalg.norm(w); vh=w/sp; d=c-q; f=vh@d; D2=d@d
        if f>0 and D2-f*f<=R*R and f-math.sqrt(R*R-D2+f*f)<sp:
            g=f-math.sqrt(R*R-D2+f*f); H.append(T); p=q+g*vh; n=(p-c)/np.linalg.norm(p-c); r=vh-2*(vh@n)*n; nv=r*sp*.5; nv[1]-=.6
            if np.linalg.norm(nv)<10: nv=n*10
            v=nv; q=p+nv*.5; continue
        v=v-[0,.6,0]; q=q+v*.5
        if q[1]<300: break
    return H
if 1:
    for up in np.arange(42,54,1.):
        print(up,[(lambda h:'%d/%d'%(h[0],h[1]-h[0]) if len(h)>1 else '--' if h else '..')(simA(*con(up,dx),103)) for dx in range(-14,15,2)])
