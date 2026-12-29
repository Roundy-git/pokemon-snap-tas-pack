import sys,zipfile; sys.path.insert(0,'/srv/bz'); import tr
def rd(f): return {int(i):(b.strip(),int(x),int(y)) for i,b,x,y in (l.strip('\n').split('|') for l in open(f))}
W='/srv/bz/w/'; q={}
for f,a,b in((W+'n.csv.in',0,3963),(W+'ks.csv.in',3963,4800),(W+'k71.csv.in',4800,6320)):
    d=rd(f); 
    for i in range(a,b): q[i]=d.get(i,('',0,0))
    print(f,min(d),max(d))
def ramp(tot,n):
    s=1 if tot>0 else -1; t=abs(tot); w=[min(i+1,n-i,10) for i in range(n)]; v=[max(8,round(t*x/sum(w))) for x in w]; d=t-sum(v); i=n//2; k=0
    while d: v[(i+k)%n]+=1 if d>0 else -1; d+=-1 if d>0 else 1; k=(k+1)%12
    return [s*x for x in v]
X=ramp(-1274,44); Y=ramp(1369,44); print(X,Y)
for i in range(5700,5870): q[i]=(q[i][0],0,0)
for i in range(44): q[5790+i]=(q[5790+i][0],X[i],Y[i])
E=[v for k,v in sorted(rd(W+'e.csv.in').items())]
L=[q[i] for i in range(6318)]+E+[('',0,0)]*60
print(len(L),[(i,L[i]) for i in range(1,6330) if L[i][0]!=L[i-1][0]])
tr.make_bk2('/srv/bz/w/t3.bk2',L)
a=zipfile.ZipFile('/srv/bz/w/t3.bk2'); r=zipfile.ZipFile('/srv/bz/w/fin_r.bk2'); o=zipfile.ZipFile('/srv/bz/w/low.bk2','w',zipfile.ZIP_DEFLATED)
for n in a.namelist(): o.writestr(n,r.read(n) if n=='Header.txt' else a.read(n))
o.close(); assert sum(l.startswith('|') for l in zipfile.ZipFile('/srv/bz/w/low.bk2').read('Input Log.txt').decode().splitlines())==len(L)
