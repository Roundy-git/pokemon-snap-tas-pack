import pickle,glob,sys; sys.path.insert(0,'/tmp/w')
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): from f import bonus
R=sum((pickle.load(open(f,'rb')) for f in glob.glob('/tmp/w/map2_*.p')),[]); B=lambda a:bonus(a[1],a[2]) if a[1]>=4 else 0
print(len(R),'M3 clear max',max(a[3] for a in R),'M3 tot max',max(a[4] for a in R),{t:sum(B(a)>=t for a in R) for t in(90,100,110,120,130)})
for x0 in range(-2145,-2025,10):
    s=''
    for t0 in range(0,50,5):
        c=[a for a in R if x0<=a[0][0]<x0+10 and t0<=a[0][1]<t0+5]; n=len(c) or 1; s+=' %3d/%2d%%'%(sum(map(B,c))/n,100*sum(B(a)>=90 for a in c)/n)
    print(x0,s)
print(sorted([(B(a),a[1],a[2],[round(q,1) for q in a[0]]) for a in R],reverse=True)[:12])
