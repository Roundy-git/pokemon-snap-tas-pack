from drv import *
def offs(ci,cj):
    """for each Charmander and flying apple: is cj one step behind (-1), level (0) or ahead (+1) of the simulator started at ci"""
    d=int(cj[0]['T'])-int(ci[0]['T']); R=[]; S=[]
    for k in(-1,0,1):
        if d+k<0: S.append(None); continue
        z=ci.copy(); cr.run(z,d+k); S.append(z)
    n=int(ci[0]['n']); out=[]
    for m in range(n):
        g=cj[0]['c'][m]; e=[9e9 if z is None else math.hypot(g['x']-z[0]['c'][m]['x'],g['z']-z[0]['c'][m]['z'])+.05*abs((g['at']-z[0]['c'][m]['at']+16)%32-16)*(g['st']==z[0]['c'][m]['st']) for z in S]; k=min(range(3),key=lambda i:e[i]); out.append((k-1,e[k]))
    for a in range(int(cj[0]['na'])):
        g=cj[0]['a'][a]
        if not(g['on'] and g['fly']==1): continue
        e=[9e9 if z is None else min([math.dist(g['p'],b['p']) for b in z[0]['a'][:z[0]['na']] if b['on'] and b['fly']==1] or [9e9]) for z in S]; k=min(range(3),key=lambda i:e[i])
        if e[k]<8: out.append((k-1,e[k]))
    return out
def pick(caps):
    """latest snapshot that is a complete game step"""
    best=(9,0)
    for i in range(max(1,len(caps)-3)):
        bad=0; err=0
        for j in range(i+1,min(len(caps),i+7)):
            o=offs(caps[i],caps[j]); bad=max(bad,0); bad+=sum(1 for k,e in o if k>0); err+=sum(e for k,e in o)/len(o)
        s=(bad,err/6); 
        if s[0]<best[0] or (s[0]==best[0] and s[1]<best[1]-.05): best=(s[0],s[1],i)
    return best
if __name__=='__main__':
    for t in sys.argv[1:]:
        P=L('gb'+t,'/srv/bz/w/%s.State'%t,60); C=[]
        for i in range(6): P.step()
        for i in range(45): P.step(); C.append(capS(P))
        P.e.close(); pickle.dump(np.concatenate(C).tobytes(),open('gb_%s.dat'%t,'wb')); b=pick(C[:12]); print(t,'pick',b,'T',C[b[2]][0]['T'])
        for j in range(b[2]+1,45): o=offs(C[b[2]],C[j]); print(C[j][0]['T'],[k for k,e in o],[round(e,1) for k,e in o])
