import pickle
R={k:pickle.load(open('rail%d.p'%k,'rb')) for k in (0,5,10)}
for k in R:
    print(k); last=None
    for b,p,E,A,T in R[k]:
        if b>=1 and (last is None or p-last>.05 or p<last): last=p; print(b,round(p,3),[round(x) for x in E],T,end=' | ')
    print()
