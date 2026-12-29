from B import *
w,base,L,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); g=G('w'+w,110); g.load(base); S=[g.e.w(0x80040F40)]; T=[g.T]; EV={}; RR=[]; g.ev=dict(pickle.load(open('st/%s.p'%base,'rb'))[2]); i=0; n2=None
while 3 not in g.ev and i<420:
    r='' if i<L or (n2 is not None and i<n2+b) else 'R'; g.step(r); RR.append(r); i+=1; g.watch(); S.append(g.e.w(0x80040F40)); T.append(g.T)
    for k in g.ev: EV.setdefault(k,i)
    if 2 in g.ev and n2 is None: n2=i
def nd(a,b):
    n=0
    while a!=b and n<5000: a=(a*0x343FD+0x269EC3)&0xffffffff; n+=1
    return n
D=[nd(a,c) for a,c in zip(S,S[1:])]; print(base,L,b,EV,g.ev,g.q()); pickle.dump((S,D,EV,T,RR),open('sd_%s.p'%base,'wb')); g.e.close()
