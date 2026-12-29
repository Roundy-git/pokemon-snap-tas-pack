from reaimmap import *
f,n=sys.argv[1],int(sys.argv[2]); J=[];I=[]
for t,s,er,p,l in pickle.load(open(f+'.sh','rb')):
    if not int(sys.argv[3])<=t<=int(sys.argv[4]): continue
    y,pi=vw(p)
    for a in range(-6,13):
        for b in range(-2,13): J.append(reaim(p,y+a*.0075,pi+b*.0075)); I.append((t,a,b))
R=prun(J,n=n); D={i:z for i,z in zip(I,R)}
for t in sorted({i[0] for i in I}):
    print(t,max((D[i]['score'],i[1:],D[i]['clr'][0],D[i]['tot'][0]) for i in I if i[0]==t),'n4400',sum(D[i]['score']>=4400 for i in I if i[0]==t))
    for b in range(12,-3,-1): print(' '.join('%4d'%D[t,a,b]['score'] for a in range(-6,13)))
