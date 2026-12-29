from oracle import *
for t in sys.argv[1:]:
    o=pickle.load(open(f'/tmp/w/fin_{t}.p','rb'))
    for p,a in zip(o,prun(o,n=1)):
        k=[k for k in range(12) if struct.unpack('>I',p[0x20+24*k:0x24+24*k])[0]>>19==143][0]
        print(t,'SCORE',a['score'],'clear/total',a['clr'][k],a['tot'][k],'pose',p[0x23+24*k],'t',getpk(p,k)[0],struct.unpack('>6f',p[8:32]))
