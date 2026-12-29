from snipe import *
L=pickle.load(open('gd_s1.pk','rb')); b=SB('dbg','gd_s1.State',secs=50); D=L['D']; s=b.st(); print(s['T'],s['m'],[round(v) for v in s['G']],D['face']); tr=[]
if D['face']!='2': b.press('C_Right'); b.wait(15)
r=snipe(b,(5510,-2436),minT=s['T']+50,tr=tr,nmax=130); print(r[:2],s['T'],solve(b.e,s,(5510,0,-2436))); print(*tr[::3],sep='\n'); b.e.close()
