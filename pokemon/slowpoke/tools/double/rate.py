from s2bot import *
L=pickle.load(open('ca_t3.log','rb')); 
for ax in('x','y'):
    pass
b=SB('rt','ca_t3.State',L[0]); b.press('C_Right'); b.wait(70); b.save('rt0')
for ax in 'xy':
    for v in (0,8,-8,12,24,60):
        b.load('rt0.State',[]); s0=b.st(); c0=cur(b.e,s0['E']); q=[]
        for i in range(12):
            b.e.step('',v if ax=='x' else 0,v if ax=='y' else 0); s=b.st(); q.append(cur(b.e,s['E']))
        for i in range(4): b.e.step(''); 
        s=b.st(); k=0 if ax=='x' else 1; q0=c0[k]
        print(ax,v,'per tick',[round((q[i][k]-q0),5) for i in(0,1,2,5,11)],'after stop',[round(v-w,5) for v,w in zip(cur(b.e,s['E']),c0)])
b.e.close()
