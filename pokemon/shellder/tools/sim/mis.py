import sys,os; os.environ['QR']='(0,0,0)'; src=open('/tmp/sh/s/sp.py').read().split("if __name__=='__main__'")[0]; exec(src)
base=pickle.load(open('R_l2.p','rb'))[0]; v0=base[2].copy(); v0[11]=v0[18]=0
# config from fp2 log
v=v0.copy(); v[6]=1.305; v[7]=-.18; v[9]=12; v[12:16]=[3,14,28.5,51]; opt(0,7,0)
PA=np.array([[145,193,172,107,2.2296,0.]]*30); NBR=np.zeros((30,24),'i4'); C.setpool(P(PA),NBR.ctypes.data_as(ipp),30,24); s=math.asin((93.5-100)/15); v[8]=s
r=scp(0,v); print(round(r['s']),r['o'].tolist(),r['ids'],r['D'].round(2).tolist(),r['E'])
ph=photo(v,r)
def drop(p,keep):
    for n in range(4):
        if n not in keep: p=p[:0x20+24*n]+struct.pack('>I5f',0xfff80000,0,0,0,0,0)+p[0x38+24*n:]
    return p
def anims(p,a):
    for n in range(4): p=p[:0x24+24*n]+struct.pack('>f',a)+p[0x28+24*n:]
    return p
print([hex(struct.unpack('>I',ph[0x20+24*n:0x24+24*n])[0]) for n in range(6)])
L=[('all',ph),('main+S1',drop(ph,[0,1])),('main+S2',drop(ph,[0,2])),('no S4',drop(ph,[0,1,2])),('main+S4',drop(ph,[0,3]))]+[('anim%d'%a,anims(ph,a)) for a in (0,8,20,40)]
for (n,p),g in zip(L,prun([x[1] for x in L],n=1)): print(n,g)
for a in (0,8,12,20,40): w=v.copy(); w[9]=a; q=scp(0,w); print('sim anim',a,round(q['s']),q['o'].tolist())
