import numpy as np,pickle; from PIL import Image,ImageDraw
g=np.load('g4.npz'); H,T,xs,zs=g['H'],g['T'],g['xs'],g['zs']
BAD=[0x007F66,0x00FF00,0x337FB2,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2]
col={0x7f6633:(60,50,40),0x7f7f7f:(190,190,190),0xff4c19:(200,60,20),0x7f4c00:(150,110,60),0x00ff00:(0,120,0),0x337fb2:(40,90,160)}
I=np.zeros(T.shape+(3,),'u1')
for k,v in col.items(): I[(T&0xffffff)==k]=v
x0,x1,z0,z1=-10600,-5200,-200,3600
j0,j1=np.searchsorted(xs,[x0,x1]); i0,i1=np.searchsorted(zs,[z0,z1])
s=4; im=Image.fromarray(I[i0:i1,j0:j1]).resize(((j1-j0)*s,(i1-i0)*s),0); d=ImageDraw.Draw(im); P=lambda x,z:((x-x0)/20*s,(z-z0)/20*s)
L=pickle.load(open('rdN.p','rb'))
for c,_ in L: 
    a,b=P(c['eye'][0],c['eye'][2]); d.point((a,b),(255,255,0)); d.point((a+1,b),(255,255,0))
for c,_ in L[::60]: a,b=P(c['eye'][0],c['eye'][2]); d.text((a,b),'%d:%.2f'%(c['blk'],c['p']),(255,255,0))
for q in L[3][1]:
    a,b=P(q['x'],q['z']); d.ellipse((a-4,b-4,a+4,b+4),outline=(0,255,255)); d.text((a+5,b),'%d/%d'%(q['id'],q['beh']),(0,255,255))
im.save('map4.png'); print(im.size)
for q in L[3][1]: print(q['id'],q['beh'],[round(q[k]) for k in 'xyz'],q['anim']&0xffffffff,q['st'])
for c,P_ in L[3::100]: print(c['blk'],round(c['p'],3),[round(v) for v in c['eye']],len([1 for q in P_ or [] if q['id']==4]))
