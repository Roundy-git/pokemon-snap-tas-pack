import sys; A=sys.argv[:]; sys.argv=[A[0],A[1],A[2],A[3],'0']
exec(open('sm.py').read().split("if __name__")[0])
c=eval(A[4])[w]; m=c['m']; X=[0]*20+ramp(26,c['A'][0])+[0]*17+[0]*3+ramp(m,c['X'],8,8); Y=[0]*20+ramp(42,c['A'][1],6,10)+[0]+[0]*3+ramp(m,c['Y'],8,8); X+=[0]*(132-len(X)); Y+=[0]*(132-len(Y))
cl=lambda v:(lambda q:q if abs(q)>5 or q==0 else 0)(int(round(v)))
g.load(N); g.ev=dict(pickle.load(open('st/%s.p'%N,'rb'))[2])
for i in range(132): g.step('R'+(' A' if i==63 else ''),0 if i==63 else cl(X[i]),0 if i==63 else cl(Y[i]))
Z='Z%s%d'%(TG,w); g.save(Z); ev=dict(g.ev); L=[]; seen=set(); res=[]
def flush():
    global L
    O=oracle.prun([x[1] for x in L],n=1)
    for (s,b,inp,T),o in zip(L,O):
        v=rec_view(b)[1:]; res.append((o['score'],s,v)); 
        if o['score']>=5290: print(w,s,'view %.4f %.4f'%v,o['score'],o['same'],o['clr'][:3],flush=True); pickle.dump((c,s,b,inp,Z,N,o,T),open('shots/F%d_%d_%s_%s.p'%(o['score'],w,TG,'_'.join(map(str,s))),'wb'))
    L=[]
while time.time()-t0<100:
    s=(R.randint(*c['zx']),R.randint(*c['zy']),R.choice((7,8,9,10)),R.choice((7,8,9,10)),R.choice(c['P']))
    if s in seen: continue
    seen.add(s); g.load(Z); g.ev=dict(ev); zx=[0]*9+ramp(s[2],s[0],3,3)+[0]*9; zy=[0]*9+ramp(s[3],s[1],3,3)+[0]*9
    for i in range(s[4]-132): g.step('R Z',cl(zx[i]),cl(zy[i]))
    T0=g.T; g.step('Z A R'); g.step('Z A R')
    for _ in range(6): g.step('Z R')
    b=bytes(g.e.rd(0x800B0598,0x3a0)); k=T0-g.ev[3][0]-1+K23; t=[oracle.getpk(b,i)[0] for i in range(3)]; q=min(range(3),key=lambda i:(lambda d:min(d,59-d))(abs(t[i]-.8*k%59))); L_=[b[0x20+24*i:0x38+24*i] for i in range(3)]; L.append((s,b[:0x20]+L_[q]+b''.join(L_[i] for i in range(3) if i!=q)+b[0x68:],list(g.inp),T0))
    if len(L)>=30: flush()
flush(); res.sort(reverse=True); print(w,len(res),[(r[0],r[1],round(r[2][0],4),round(r[2][1],4)) for r in res[:4]]); g.e.close()
