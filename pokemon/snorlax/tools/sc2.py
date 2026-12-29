from sl import *
t0=time.time(); ph=[];M=[]
rom=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read(); k=bytes.fromhex('3dcccccd41c800008017eba080182230'); o=rom.find(k)
for i in range(10): h=rom[o+20*i:o+20*i+20]; print('anim',i,struct.unpack('>2f',h[:8]),h[8:12].hex())
Y=struct.unpack('>f',bytes.fromhex('402d9168'))[0]
for x in range(-560,700,20):
    E=at_x(x); d=math.dist(E,SP)
    for t in range(0,40,2):
        ph.append(setpk(mk(E,None,t,32,24+160/d*fl),2,yaw=Y));M.append((x,round(d),t))
r=prun(ph); print(len(ph),time.time()-t0); pickle.dump((M,r),open('/tmp/w/sc2.p','wb'))
B={}
for m,a in zip(M,r): B.setdefault(m[:2],[]).append((S(a),m[2]))
for k,v in B.items(): 
    v.sort(key=lambda q:-q[0][0]); print(k,v[:3])
