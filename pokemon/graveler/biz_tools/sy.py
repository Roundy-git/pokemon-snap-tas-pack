import sys; sys.path.insert(0,'/tmp/w/emu'); FL=sys.argv[1:]; sys.argv=sys.argv[:1]; import bs
PH={};W={};E={}
for fn in FL:
    for l in open(fn):
        q=l.strip().split(',')
        if q[1]=='PHOTO': PH[q[0]]=bytes.fromhex(q[2])
        elif q[1]=='WAIT': W[q[0]]=q[2:]
        else: E.setdefault(q[0],{})[int(q[2])]=q[3:]
P=[bs.sw(p,bs.k0(p)) for p in PH.values()]
for s,p,x in zip(PH,P,bs.prun(P)): print(s,W[s],E[s].get(2609),E[s].get(2610),E[s].get(2611),*bs.info(p)[:3],bs.info(p)[3][0],x['score'],x['same'])
