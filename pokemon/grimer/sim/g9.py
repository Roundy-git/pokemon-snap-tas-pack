exec(open('/tmp/m/g7.py').read().split('\nif __name__')[0]); import ver
def h(j):
    nm,P,p,t,s=j; L.setfix(7); L.setlim(1e-6,15.); q=init(p,{0:P[0],1:P[1],2:P[2]+(4*36+t,)},2); m=q[13:]; E=eye(q); q[4]=math.atan2(620+250-E[1],math.hypot(m[0]-E[0],m[1]-E[2]))
    v,x,q=anneal(2,7,fidx(p-.008),fidx(p+.008),2500,s,q); return x,v,j,q
if __name__=='__main__':
    t0=time.time()
    S={'real spots, Grimer3 as in the Muk run':[(870,-231,5.12,5),(865,1350,5.09,5),(-211,2945,5.97)],
       'same, Grimer3 at its other spot':[(870,-231,5.12,20),(865,1350,5.09,20),(-252,2939,.12)],
       'Grimer1 walking, Grimer2 at 780':[(960,-300,1.,40),(780,1450,2.,5),(-211,2945,5.97)],
       'Grimer2 off at 950,1500':[(870,-231,5.12,5),(950,1500,5.09,5),(-211,2945,5.97)]}
    J=[(n,P,p,t,s) for n,P in S.items() for p in(1.29,1.31,1.33,1.345,1.36,1.375) for t in(27,29,31) for s in(1,2)]
    with Pool(4) as o: O=o.map(h,J,chunksize=2)
    B={}
    for o in O:
        k=(o[2][0],o[2][2],o[2][3]); B[k]=max(B.get(k,o),o,key=lambda z:z[1])
    ks=list(B); R=ver.oracle.prun([ver.rec(B[k][3]) for k in ks]); D=dict(zip(ks,R)); pickle.dump((B,D),open('g9.p','wb'))
    for n in S:
        print(n)
        for p in(1.29,1.31,1.33,1.345,1.36,1.375): print('   p%.3f'%p,' '.join('t%d sim%d game%d(+%d)'%(t,B[(n,p,t)][0],D[(n,p,t)]['score'],D[(n,p,t)]['same']) for t in(27,29,31)))
    print(time.time()-t0)
