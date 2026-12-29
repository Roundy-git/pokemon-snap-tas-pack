import pickle,numpy as np
a=pickle.load(open('/srv/sim/cache/pose_1_9_105.pkl','rb')); b=pickle.load(open('/srv/sim/cache/pose_1_9_89.pkl','rb'))
print(b['verts'].shape,b['tris'].shape,b['mats'].shape,len(b['info']),len(a['info']))
if a['verts'].shape==b['verts'].shape:
    d=np.argwhere(a['verts']!=b['verts']); print(len(d),d[:5],a['verts'][d[0][0]],b['verts'][d[0][0]]); print((a['tris']!=b['tris']).sum(0))
import collections; print(collections.Counter(a['verts'][:,0]),collections.Counter(b['verts'][:,0]))
