import pickle,struct
for s in('t1','t2','t3','t4'):
    P=pickle.load(open(s+'.ph','rb')); B=pickle.load(open(s+'.ra','rb'))
    for k in P:
        e=struct.unpack('>6f',P[k][8:32]); b=B.get(k); an=[(struct.unpack('>I5f',P[k][0x20+24*i:0x38+24*i])) for i in range(12)]; g=[round(a[1],1) for a in an if a[0]>>19==88 and (a[0]>>13)&63==4]
        if g: print(s,k[0],k[1],k[3],k[4],'E %.0f %.0f %.0f'%e[:3],'at',g[0],b and b[0],b and b[1])
