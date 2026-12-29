from traj import *
P=json.load(open('/tmp/m/path.json')); pr=[(p[1],p[3],p[4]) for p in P if p[2]==0 and p[1]>300]
def los(E,tg): 
    d=np.array(tg)-np.array(E); n=np.linalg.norm(d); v=d/n*50; a=[np.array(E,'f8'),v,np.array(tg,'f8')]
    # straight: test triangles directly
    t=T.reshape(-1,3,3).astype('f8'); e1=t[:,1]-t[:,0]; e2=t[:,2]-t[:,0]; h=np.cross(d,e2); de=(e1*h).sum(1); de[abs(de)<1e-6]=1e-6; s=np.array(E)-t[:,0]; u=(s*h).sum(1)/de; q=np.cross(s,e1); w=(q@d)/de; k=(e2*q).sum(1)/de
    return not ((u>=0)&(w>=0)&(u+w<=1)&(k>.001)&(k<.985)).any()
if __name__=='__main__':
    for nm,pts in(('G1',[(2450,-585),(2380,-640),(2300,-600),(2250,-600),(2150,-600),(2000,-600),(1700,-600)]),('G2',[(1800,1590),(1650,1700),(1500,1600),(1300,1500),(1100,1500),(900,1560)])):
        print(nm,pts)
        for i in range(0,len(pr)-1,14):
            t,p,c=pr[i]; vy=(pr[i+1][2][1]-c[1])/2
            if p>.75: break
            r=[]
            for x,z in pts:
                y,a=aims(c[:3],(0,vy,0),(x,1090,z),R=90); r.append('%s%d'%('V' if los(c[:3],(x,1120,z)) else '-',len(a)))
            print('p%.3f y%.0f'%(p,c[1]),r)
