from sc1 import *
def bonus(c,t):
    if c<4 or t<=0: return 0
    c2=min(c,768); s=int(((.2+.8*(c2-4)/764)*1000+5)/10)*10; return int((min(1,c/t)*s+5)/10)*10
if __name__=='__main__':
    J=[];K=[]
    for m0 in np.arange(5.6,6.15,.05):
        m,E=eye(m0); b=int(m); P=LP[b][0]
        for t in range(6,265,12):
            y=math.atan2(P[2]-E[0],P[4]-E[2])
            J.append(mk(b,E,aim(E,y+.01,-.02),[(0,102.),(1,float(t)),(2,float(t))])); K.append((round(m,3),t))
    R=prun(J); Z={k:r for k,r in zip(K,R)}
    ms=sorted({k[0] for k in Z}); ts=sorted({k[1] for k in Z})
    for i in (1,2):
        print('lapras',i,ms)
        for t in ts: print(t,['%d/%d/%d=%d'%(*(lambda r:(r['clr'][i],r['px'][i],r['tot'][i],bonus(r['clr'][i],r['tot'][i])))(Z[m,t]),) for m in ms])
    print([ (m,Z[m,102]['score'],Z[m,102]['same'],Z[m,102]['clr'][:3],Z[m,102]['tot'][:3]) for m in ms])
