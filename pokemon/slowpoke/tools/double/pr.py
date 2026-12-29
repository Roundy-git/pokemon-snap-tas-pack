from snipe import *
i=int(sys.argv[1]); b=SB('pr%d'%i,'r1N_2800.State',secs=100); b.old=[]; b.press('C_Left'); b.wait(16)
b.wait([0,60,120][i]); b.save('pr%d_a'%i); b.press('C_Right'); b.wait(15); b.save('pr%d_b'%i)
for T in ((5492,-2446),(5500,-2604)):
    b.load('pr%d_b.State'%i,[]); n0=[a for a,_ in items(b.e)]; tr=[]
    ok,er,s=snipe(b,T,tr=tr,nmax=120); print(T,ok,'T',s['T'],'m',round(s['m'],3),'cart',[round(v) for v in s['G']],[round(v,1) for v in er],'cur',[round(v,2) for v in cur(b.e,s['E'])],'solve',solve(b.e,s,(T[0],0,T[1])))
    if not ok: print(tr[::12])
    b.press('A'); q=[]
    for k in range(80):
        b.step(); s=b.st(); a=[(P[0]+s['W'][0],P[1]+s['W'][1],P[2]+s['W'][2]) for o,P in items(b.e) if o not in n0]
        if a and k%5==0: q.append([round(v) for v in a[-1]])
    print('   path',q,flush=True)
b.e.close()
