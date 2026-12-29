from s1 import *
import random; random.seed(2); p=pickle.load(open('/tmp/w/top4520.p','rb'))[0][1]; E=struct.unpack('>3f',p[8:20]); at=struct.unpack('>3f',p[20:32]); d=[at[i]-E[i] for i in range(3)]
Y=math.atan2(d[0],d[2]); P=math.asin(d[1]/20); u=math.radians(30/48); ph=[];K=[]
def mk(dx,dt,ax,ay):
    e0=eye_at(E[0]); e1=eye_at(E[0]+dx); E2=[E[i]+e1[i]-e0[i] for i in range(3)]; q=getpk(p,0)[1:4]
    y=Y+ax*u+math.atan2(q[0]-E2[0],q[2]-E2[2])-math.atan2(q[0]-E[0],q[2]-E[2]); z=P+ay*u
    return setpk(setf(p,8,*E2,E2[0]+20*math.cos(z)*math.sin(y),E2[1]+20*math.sin(z),E2[2]+20*math.cos(z)*math.cos(y)),1,t=getpk(p,1)[0]+dt)
g=lambda s:random.gauss(0,s)
for n,f in(('aim .05px',lambda:(0,0,g(.05),g(.05))),('aim .1',lambda:(0,0,g(.1),g(.1))),('aim .25',lambda:(0,0,g(.25),g(.25))),('aim 1',lambda:(0,0,g(1),g(1))),('aim 2.5',lambda:(0,0,g(2.5),g(2))),('phase .5',lambda:(0,g(.5),0,0)),('phase 1.5',lambda:(0,g(1.5),0,0)),('cart .5',lambda:(g(.5),0,0,0)),('cart 2',lambda:(g(2),0,0,0))):
    for i in range(260): ph.append(mk(*f())); K.append(n)
r=prun(ph,n=4); D={}
for k,a in zip(K,r): D.setdefault(k,[]).append(a['score'])
for k,v in D.items(): v.sort(); print(k,'med',v[130],'max',v[-1],{t:'%.1f%%'%(100*sum(x>=t for x in v)/len(v)) for t in(4450,4490,4500,4510,4520,4530)})
