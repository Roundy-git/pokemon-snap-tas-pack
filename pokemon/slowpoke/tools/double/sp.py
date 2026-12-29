from s2bot import *
b=SB('sp','id_s9.State',secs=100); D=pickle.load(open('id_s9.pk','rb'))['D']; print(D)
A=[D['p2'],D['p1']]; k=[None,None]
for i in range(900):
    b.step()
    if i%4: continue
    s=b.st()
    for j in(0,1):
        p=b.slow(s,A[j])
        if p and math.hypot(p['x']-A[j][0],p['z']-A[j][1])<60:
            A[j]=(p['x'],p['z'])
            if p['k']!=k[j]: k[j]=p['k']; print('S%d'%(2-j),s['T'],round(s['m'],3),hex(k[j])[-5:],round(p['x'],2),round(p['z'],2),round(p['yaw'],3),flush=True)
print(A,s['T'],s['m'])
b.e.close()
