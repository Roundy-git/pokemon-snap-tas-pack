from land import *
L=Land('n','i'); R=[]
for a in [(-382,16),(-381,15),(-380,15),(-392,71),(-362,16)]:
    ux,uy=a
    for it in range(2):
        r=L.go(8329,ux,uy); gx=(178.559008-r[2]+180)%360-180; gx/=TX; gy=(r[3]+10.435297)/TY; print(a,'landed %.2f %.2f'%(gx,gy),'t',round(r[4],2),flush=True); R.append((a,r))
        ex,ey=a[0]-gx,a[1]-gy
        if abs(ex)<.4 and abs(ey)<.4: break
        ux+=ex; uy+=ey
pickle.dump(R,open('/srv/bz/w/l3.p','wb')); L.e.close()
