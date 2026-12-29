from photo import *
# clean-frame trace around the last apple's landing
tag=sys.argv[1]; x=pickle.load(open(tag+'.p','rb')); P=L('at'+tag,'/srv/bz/w/%s.State'%tag,60)
for i in range(6): P.step()
P.settle(14); q=capS(P); z=q.copy(); T0=int(q[0]['T']); C=[q]
fl=lambda S:[(np.round(a['p'],2).tolist(),np.round(a['v'],2).tolist(),int(a['fly'])) for a in S[0]['a'][:S[0]['na']] if a['on'] and a['rest']<30]
F=lambda c:'%.1f,%.1f s%d a%.1f y%.2f'%(c['x'],c['z'],c['st'],c['at'],c['yaw'])
while P.T()<T0+40:
    P.step()
    if not P.done: continue
    g=capS(P); C.append(g); cr.run(z,int(g[0]['T'])-int(z[0]['T'])); e=np.round([math.hypot(a['x']-b['x'],a['z']-b['z']) for a,b in zip(g[0]['c'],z[0]['c'])],2)
    print(g[0]['T'],'err',e,'dat',np.round(g[0]['c']['at']-z[0]['c']['at'],1),'\n   apple G',fl(g),'\n   apple S',fl(z),'\n   mon0 G',F(g[0]['c'][0]),'S',F(z[0]['c'][0]),'mon1 G',F(g[0]['c'][1]),'S',F(z[0]['c'][1]),'mon2 G',F(g[0]['c'][2]),'S',F(z[0]['c'][2]))
P.e.close(); pickle.dump(np.concatenate(C).tobytes(),open('at_%s.dat'%tag,'wb'))
