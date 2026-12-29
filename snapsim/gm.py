from ph import *
def gm(D,i,k,show=1):
    b=open(f'/srv/bz/w/{D}/{i}.ram','rb').read(); s=extract(b); g=[x for x in s['groups'] if x[0]==10][k]; f,own,bef,ter=run(s); F,O,B=truth(b,s)
    u,c=np.unique(s['tris'][g[1]:g[2],3],return_counts=True)
    for q,n in zip(u,c): I=s['info'][q]; print(D,i,k,n,hex(I['ol']),hex(I['oh']),hex(I['gm']),I['ton'],[hex(x) for x in I['cc']],'prim',hex(I['prim']),'env',hex(I['env']),'bl',hex(I['blendc']),'tile',{t:[hex(z) for z in v] for t,v in I['tile'].items()} if show else '',I['timg'],I['scale'],I['load'] if show else '', 'valpha',np.unique(s['verts'][s['tris'][g[1]:g[2]][s['tris'][g[1]:g[2],3]==q][:,:3].ravel(),6])[:5])
    print((O[k]!=0xfffc).sum(),(own[k]!=0xfffc).sum()); return s,F,O,B,f,own,bef
if __name__=='__main__':
    gm('gx2',4,0); gm('gx0',0,1); gm('gr1',3,1)
