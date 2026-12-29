import sys,glob,struct
sys.path.insert(0,'/tmp/w/emu'); FL=sys.argv[1:]; sys.argv=sys.argv[:1]; import bs
D={};PH={}
for fn in FL:
    for l in open(fn):
        q=l.strip().split(',')
        if q[0]=='SEED' or len(q)<8: 
            if len(q)>2 and q[1]=='PHOTO' and len(q[2])==0x3a0*2: PH[int(q[0])]=bytes.fromhex(q[2])
            continue
        if q[1]=='PHOTO': PH[int(q[0])]=bytes.fromhex(q[2]); continue
        D.setdefault(int(q[0]),{})[int(q[2])]=q
r=D[0]
for s,d in D.items():
    f=lambda i,df: d[df][i] if df in d else '-'
    first=next((k for k in sorted(d) if k in r and d[k][3:6]!=r[k][3:6]),None); yaw=next((k for k in sorted(d) if k in r and d[k][7:13]!=r[k][7:13]),None)
    arr=[next((k for k in sorted(d) if k>850 and d[k][13]==str(n)),None) for n in(1,2,3)]
    print(s,'cart diff from df',first,'cam diff',yaw,'arrive',arr,'| f@1100',f(1,1100),'p@1000',f(3,1000))
    for df in(900,1000,1100,1149): print('   ',df,f(6,df),f(14,df),[x.split(':',1)[1] for x in (d[df][15:] if df in d else [])])
P=[bs.sw(p,bs.k0(p)) for p in PH.values()]
for s,p,x in zip(PH,P,bs.prun(P)): print(s,*bs.info(p),x['score'],x['same'],x['clr'][:5])
