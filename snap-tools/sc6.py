from oracle import *
for t in sys.argv[1:]:
    d=pickle.load(open(f'/tmp/w/b6_{t}.p','rb')); 
    if not d['photos']: print(t,'none'); continue
    for p,a in zip(d['photos'],prun(d['photos'])):
        ids=[struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>19 for i in range(12)]; m=[i for i in range(12) if ids[i]==52]
        print(t,'score',a['score'],'same',a['same'],'cart x',round(struct.unpack('>f',p[8:12])[0],1),'M1',a['px'][0],a['clr'][0],a['tot'][0],'pose',p[0x23],'| others',[(a['clr'][i],a['tot'][i],round(getpk(p,i)[0],1)) for i in m[1:]],'M1 at',[round(v) for v in getpk(p,0)[1:4]])
