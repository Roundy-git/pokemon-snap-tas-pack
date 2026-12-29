from B import *
w=int(sys.argv[1]); nL=int(sys.argv[2]); lim=float(sys.argv[3]); g=G('w%d'%w,300); t0=time.time(); jj=list(range(*map(int,sys.argv[4].split(','))))[w::3]; out=[]
for j in jj:
    if time.time()-t0>lim: break
    g.load('A1'); i=0
    while True:
        b='R'
        if i==0: b='R C_Right'
        if i==16+nL: b='R C_Left'
        q,l=g.q()
        if i>=40+nL and i<40+nL+j: b=''   # R off for j steps
        g.step(b); i+=1; g.watch()
        if 1 in g.ev or i>700: break
    print(j,i,g.ev.get(1),'lat %.3f'%g.q()[1],round(time.time()-t0),flush=True)
    if g.ev.get(1,(0,0))[1]==91:
        g.save('B1_%d_%d'%(nL,j)); out.append(j)
        pass
g.e.close()
