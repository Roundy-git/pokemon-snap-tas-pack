from m6 import *
Q=[(241,219,25.2,54.5),(241,219,25.6,55.),(241,219,26.,55.5),(241,219,26.4,56.),(241,219,26.8,56.5)]
J=[(p,tf,tm,my,fy,i) for i,(p,(my,fy,tf,tm)) in enumerate((p,q) for p in(.0735,.0755,.0775) for q in Q)]
t=time.time() if 'time' in globals() else 0
for a,i,j,o in mp.Pool(4).map(g,J,chunksize=1): print(a[:3],i,j,[(int(r[11]),round(r[12]),(round(r[5]),round(r[6])),round(r[3],3),round(r[4],3),'bob%.0f'%r[2]) for r in o[:3]])
