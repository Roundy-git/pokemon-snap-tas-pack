import sys; exec(open('s7.py').read().split("if __name__=='__main__':")[0].replace("tags=sys.argv[1:]; ","sys.argv=['x','N2'];"))
ph=[q for q in pickle.load(open('/srv/bz/j/f1S1.p','rb')) if q[0]==4637][0][1]; ph0=slot0(ph); i=photo_info(ph); b=[g for g in i['g'] if g[2][2]>-1000][0]; sb=(5,b[1],*b[2],b[3],0)
seen={c[0]:c for c in C}; ai=[k for k in range(12) if struct.unpack('>I',ph0[0x20+24*k:0x24+24*k])[0]>>19==74][1]
J=[];K=[]; r=np.random.default_rng(2)
for idx in (36,37,38,39,40):
    s=SA[idx]
    ph1=ph0[:0x20+24*ai+4]+struct.pack('>5f',s[1],*s[2:6])+ph0[0x20+24*ai+24:]
    for t in range(4636,4672,4):
        E=seen[t][9][2]
        q=max((best(E,s,sb,900,sd) for sd in range(2)),key=lambda q:q[0]); y,p=q[2][3:]
        for n in range(14): yy,pp=(y,p) if n==0 else (y+.008*r.normal(),p+.008*r.normal()); J.append(aim(ph1,E,yy,pp)); K.append((idx,t))
R=prun(J); Z={}
for k,s in zip(K,R): Z[k]=max(Z.get(k,0),s['score'])
for idx in (36,37,38,39,40): print(SA[idx][1],[Z[idx,t] for t in range(4636,4672,4)])
print([[round(x) for x in seen[t][9][2]] for t in range(4636,4672,4)])
