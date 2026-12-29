import sys,struct,pickle,math,numpy as np; PP=pickle.load(open('paths.p','rb'))
for t in sys.argv[1:]:
    d=pickle.load(open('/tmp/cl/st/live_%s.x'%t,'rb')); b=d['b']; r=d['r']; w=r['rows'][d['m']]; o=[]
    for n in range(12):
        ww,at,x,y,z,yw=struct.unpack('>I5f',b[0x20+24*n:0x38+24*n])
        if ww>>19!=90: continue
        for i in range(3):
            D=np.linalg.norm(np.array(PP[i])-np.array([x+6000,y,z-3500]),axis=1); k=int(D.argmin())
            if D[k]<3: o.append('S%d k%d(%d) h%.1f'%(i+1,k,w[i],((math.degrees(yw)-2*k)%360)/6))
    print(t,d['sc']['score'],o,'anim',at,d['d'],'plan h3 %d-dn h1 %d'%(w[2]-r['s1']+2,w[2]-r['s2']+1),'eye y',round(struct.unpack('>f',b[12:16])[0],1),'plan',round(100+15*math.sin(d['d'][0]*2*math.pi/240)-12.9+0,1),d['info'].get('a1'),d['info'].get('a2'))
