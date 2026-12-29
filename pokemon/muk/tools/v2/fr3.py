from aim import *; from sh4 import info4
D=pickle.load(open('pwB.ph','rb')); r=D[(16716,1.3649)]; I=info4(r)[3]; print(I)
i3=[i for i in range(12) if struct.unpack('>I',r[0x20+24*i:0x24+24*i])[0]>>19==89 and getpk(r,i)[2]<700][0]; P=[(2.8491+a,-.1992+b) for a,b in ((0,0),(-.01,0),(.01,0),(0,.004),(0,-.004),(.0,.008))]
J=[];K=[]
for t in range(0,30,2):
    for y,q in P: J.append(reaim(setpk(r,i3,t=float(t)),y,q)); K.append(t)
R=prun(J,n=1); B={}
for t,z in zip(K,R): B[t]=max(B.get(t,(0,)),(z['score'],max(z['clr'])))
print(B)
