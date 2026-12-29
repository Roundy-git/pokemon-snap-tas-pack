from op import *
s,o,b,n=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); g=G('fc'+o,40); g.load(s)
g.step(b); 
for _ in range(n): g.step('')
g.save(o); z=g.z; print(o,z.m,z.di,np.array(z.at[:])-z.eye[:],g.last)
for c in (0,1,2):
    r=[]
    with mp.Pool(4) as P:
        pass
g.e.close()
