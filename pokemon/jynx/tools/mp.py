from lo import *
f,k,n,y0,p0,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),*map(float,sys.argv[4:8]); r=open(f,'rb').read(); YS=np.linspace(y0-w,y0+w,41); PS=np.linspace(p0-h,p0+h,41); Q=[(y,p) for p in PS for y in YS]
R=prun([reaim(r,*q) for q in Q[k::n]],n=1); pickle.dump((YS,PS,[z['score'] for z in R]),open('/srv/bz/j/mp_%d.p'%k,'wb'))
