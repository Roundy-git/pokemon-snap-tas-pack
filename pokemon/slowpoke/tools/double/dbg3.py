from snipe import *
L=pickle.load(open('pd_s1.pk','rb')); b=SB('dbg3','pd_s1.State',secs=70); D=L['D']; s=b.st(); print(s['T'],s['m'],s['yaw'],s['pit'],D['tA']); tr=[]
b.press('C_Right'); b.wait(15); s=b.st(); print(s['T'],s['yaw'],s['pit'])
face(b,(5498,-2145))
r=snipe(b,(5498,-2145),minT=D['tA']+46,tr=tr,nmax=200); print(r[:2],s['T']); print(*tr[::4],sep='\n'); b.e.close()
