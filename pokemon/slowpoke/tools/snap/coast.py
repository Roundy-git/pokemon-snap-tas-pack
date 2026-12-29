from snipe import *
src,out,mt=sys.argv[1],sys.argv[2],float(sys.argv[3]); lg=pickle.load(open(src+'.sl','rb'))
b=SB('coast',src+'.State',lg,secs=80); s=b.st(); 
while s['m']<mt: b.wait(8); s=b.st()
q=b.slow(s,(5631.6,-2260.9)); p=b.slow(s,(6167,-5909)); print(s['T'],s['m'],s['lat'],'S2',q and (q['x'],q['z'],q['yaw'],hex(q['k'])),'S1',p and (p['x'],p['z'],p['yaw'],hex(p['k'])))
b.save(out); D=dict(face='1',S=(q['x'],q['z'],q['yaw']),tend=0,old=[],i1=6,p2=(q['x'],q['z']),p1=(6167,-5909),tA=0,cards=[])
pickle.dump(dict(log=list(b.e.log),D=D,par=1),open(out+'.pk','wb')); b.e.close()
