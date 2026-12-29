from ph import *
st=sys.argv[1]; d=D('p1k'+st+sys.argv[2][1:4],st,secs=50)
for kr in eval(sys.argv[2]):
    d.load(st); S=[]
    while d.k<464:
        d.steer(-3.1,.115,'R' if d.k<kr else '',mx=60)
        if d.k>=440 and d.k%3==2: S.append(snap(d))
    pickle.dump(S,open('sn_%s_%d.p'%(st,kr),'wb'))
d.e.close()
