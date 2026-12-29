from s1 import *; import random
sd=int(sys.argv[1]); random.seed(sd); ph=[];K=[]
for i in range(int(sys.argv[2])):
    m=('mid',)[0]; x=random.uniform(-2122,-2111); E=eye_at(x); t=random.uniform(0,9)
    px={'left':random.uniform(-1,2.5),'right':random.uniform(61,65),'mid':random.uniform(8,26)}[m]; py=random.randint(4,18)+random.uniform(.55,1.05)
    at,_=aim_px(E,M2C,px,py); q=setpk(setf(hid,8,*E,*at),1,t=t)
    for j in range(2,12): q=q[:0x20+24*j]+bytes(24)+q[0x38+24*j:]
    ph.append(q); K.append((m,round(x,1),round(t,1),round(px,2),round(py,2)))
r=prun(ph); O=[]
for k,a in zip(K,r):
    c,T=a['clr'][1],a['tot'][1]; O.append((bonus(c,T) if c>=4 and T else 0,c,T,a['px'][1],a['wide'][1],k))
pickle.dump(O,open(f'/tmp/w/foc_{sd}.p','wb'))
