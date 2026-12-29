import sys,pickle; sys.path[:0]=['/tmp/w/emu']; from dg import *
S=pickle.load(open('/srv/bz/spots.p','rb')); D={}
for s in S:
    if 3.9076<s[0]<3.9093 and .085<s[1]<.115: D.setdefault((round(s[0],5),round(s[1],4)),s)
b=[o[2] for o in pickle.load(open('/srv/bz/bt_d3_12.p','rb')) if abs(struct.unpack('>f',o[2][0x24:0x28])[0]-5.85)<.02][1]
def setv(b,E,Y,P): return b[:8]+struct.pack('>6f',*E,E[0]+20*math.cos(P)*math.sin(Y),E[1]+20*math.sin(P),E[2]+20*math.cos(P)*math.cos(Y))+b[0x20:]
print('distinct',len(D),'move',sum(1 for k in D if abs(k[1]*200-round(k[1]*200))>.02)); J=[];K=[]
step=float(sys.argv[1]) if len(sys.argv)>1 else .0006
for k,s in D.items():
    E=eye(s[0],s[1])[:3]; y0=math.atan2(1137-E[0],1462.78-E[2])
    for dy in np.arange(-.0105,-.0035,step):
        for p in np.arange(-.0078,-.0052,.0001875): J.append(setv(b,E,y0+dy,p)); K.append((k,round(float(dy),5),p))
q=prun(J); R={}
for k,x in zip(K,q): R.setdefault(k[0],[]).append((x['score'],k[1],k[2],x['clr'][0],x['tot'][0]))
o=sorted(R,key=lambda E:[-sum(z[0]>=s for z in R[E]) for s in (4910,4900,4890,4880)])
for E in o[:14]: r=sorted(R[E],reverse=True); print(E,[z for z in r[:5]],[sum(z[0]>=s for z in r) for s in(4910,4900,4890,4880)],D[E][5][:5])
pickle.dump([(E,D[E],sorted(R[E],reverse=True)) for E in o],open('/srv/bz/spot_dense.p','wb'))
