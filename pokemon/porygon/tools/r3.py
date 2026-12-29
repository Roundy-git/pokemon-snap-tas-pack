from po2 import *; import po
HW=wide(); po.gy=lambda x,z: float(HW[int((z-1190)/4+.5),int((x-1700)/4+.5)])
R=np.load('s3.npy'); 
for q,r in zip(R[:10],prun([po.ph(q) for q in R[:10]])): print(q[13],'REAL',r['score'],r['same'],r['clr'][:3],r['tot'][:3],'m',round(q[0],3),'c',round(q[1],2),[round(float(x),2) for x in q[2:12]])
