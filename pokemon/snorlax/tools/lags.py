from oracle import *
for t in sys.argv[1:]:
    ph,log=pickle.load(open(f'/tmp/w/lag_{t}.p','rb'))
    print(t,'drawn frames',len(log),'updates',log[-1][1],'drawn cnt',log[-1][5]-log[0][5],'upd per frame',sorted(__import__('collections').Counter(b[1]-a[1] for a,b in zip(log,log[1:])).items()))
    for p,a in zip(ph,prun(ph,n=1) if ph else []):
        k=[k for k in range(12) if struct.unpack('>I',p[0x20+24*k:0x24+24*k])[0]>>19==143]
        if k: k=k[0]; print('   score',a['score'],a['clr'][k],a['tot'][k],'x',struct.unpack('>f',p[8:12])[0],'t',getpk(p,k)[0],[round(v,3) for v in struct.unpack('>3f',p[20:32])])
