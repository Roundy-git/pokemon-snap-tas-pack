from reaimmap import *
f,n=sys.argv[1],int(sys.argv[2]); J=[];I=[]; O=pickle.load(open(f+'.sh','rb')); ks=list(map(int,sys.argv[3].split(',')))
A=range(0,25,2); B=range(0,13,2)
for k in ks:
    p=O[k][3]; y,pi=vw(p)
    for a in A:
        for b in B: J.append(reaim(p,y+a*.0075,pi+b*.0075)); I.append((k,a,b))
D=dict(zip(I,prun(J,n=n)))
for k in ks:
    print(k,O[k][0],O[k][1]['p'],'n4400',sum(D[k,a,b]['score']>=4400 for a in A for b in B))
    for b in reversed(B): print(' '.join('%4d'%D[k,a,b]['score'] for a in A), D[k,24,b]['clr'][0],D[k,24,b]['tot'][0])
