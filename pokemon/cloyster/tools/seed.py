from B import *
L=int(sys.argv[1]); g=G('w0',200); g.load('B1_70_7'); S=[g.e.w(0x80040F40)]; T=[g.T]; EV={}; g.ev=dict(pickle.load(open('st/B1_70_7.p','rb'))[2]); i=0
while 3 not in g.ev and i<420:
    g.step('' if i<L else 'R'); i+=1; g.watch(); S.append(g.e.w(0x80040F40)); T.append(g.T)
    for k in g.ev: EV.setdefault(k,i)
def nd(a,b):
    n=0
    while a!=b and n<5000: a=(a*0x343FD+0x269EC3)&0xffffffff; n+=1
    return n
D=[nd(a,b) for a,b in zip(S,S[1:])]; print(EV,D); pickle.dump((S,D,EV,T),open('seed%d.p'%L,'wb')); g.e.close()
