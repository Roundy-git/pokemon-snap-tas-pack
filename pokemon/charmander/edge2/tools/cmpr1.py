from photo import *
def go(show=0,files=('rc_b.p','rc_c.p')):
    tot=[]
    for f in files:
        for n,sb,C in pickle.load(open(f,'rb')):
            q=np.frombuffer(sb,cr.SM).copy(); D={}
            for c in C: D.setdefault(int(c[0]['T']),[]).append(c)
            for T in sorted(D):
                k=T-int(q[0]['T'])
                if k<0: continue
                if k: AN.run(vp(q),k)
                best=None
                for c in D[T]:
                    e=[(c[0]['c'][i]['x']-q[0]['c'][i]['x'],c[0]['c'][i]['z']-q[0]['c'][i]['z'],wr(c[0]['c'][i]['yaw']-q[0]['c'][i]['yaw'])) for i in range(6)]; s=sum(abs(a)+abs(b)+20*abs(g) for a,b,g in e)
                    if best is None or s<best[0]: best=(s,e,c)
                tot.append(best[0])
                if show: print(n,T,'%.1f'%best[0],' '.join('(%.1f,%.1f,%.2f)'%x for x in best[1]),'st',''.join(str(int(best[2][0]['c'][i]['st'])) for i in range(6)),''.join(str(int(q[0]['c'][i]['st'])) for i in range(6)),'at %.1f/%.1f'%(best[2][0]['c'][0]['at'],q[0]['c'][0]['at']))
    return np.mean(tot)
if __name__=='__main__': print(go(1))
