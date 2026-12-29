from judge import *
F=sorted(glob.glob(sys.argv[1]),reverse=True)[:int(sys.argv[2])]; L=[]
for f in F:
    r=pickle.load(open(f,'rb')); n=os.path.basename(f).split('_')[1]; _,z=steps(ld(n),r[1],r[2]); L.append((z,r[3],r,n))
G_=game([(z,b) for z,b,_,_ in L])
for f,(z,b,r,n),s in zip(F,L,G_):
    e=z.c.eye; print(os.path.basename(f),'sim',b[0],'GAME',s,'m%.3f lat%.2f'%(z.c.m,z.c.cp),[(SN[v.st],round(v.at,1),'d%d'%math.hypot(v.x-e[0],v.z-e[2]),'f%d'%round(math.degrees((v.yaw-math.atan2(e[0]-v.x,e[2]-v.z)+math.pi)%(2*math.pi)-math.pi)),(round(v.x),round(v.z))) for v in z.v],'bt',r[2])
    if '-a' in sys.argv: print('   ',r[1])
