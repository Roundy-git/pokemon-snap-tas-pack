from s2bot import *
b=SB('sp','ka_s6.State',secs=100); A=[(5498.3,-2017.),(5833.,-4494.)]; k=[None,None]; R=[]
for i in range(950):
    b.step(); s=b.st()
    if s['T']>5540: break
    r=[s['T'],s['m'],s['E'][1]+s['W'][1]]
    for j in(0,1):
        p=b.slow(s,A[j])
        if p and math.hypot(p['x']-A[j][0],p['z']-A[j][1])<60:
            A[j]=(p['x'],p['z']); r+=[p['k'],p['t'],p['x'],p['z'],p['yaw']]
            if p['k']!=k[j]: k[j]=p['k']; print('S%d'%(2-j),s['T'],round(s['m'],3),hex(k[j])[-5:],p['t'],round(p['x'],2),round(p['z'],2),round(p['yaw'],3),flush=True)
        else: r+=[0]*5
    R.append(r)
pickle.dump(R,open('ka_tl.p','wb')); print([(r[0],round(r[4],2) if r[4] else r[4],round(r[9],2) if r[9] else 0) for r in R if r[0]>5230][::6])
b.e.close()
