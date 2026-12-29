from pd import *; import glob
C=[]
for f in sum([glob.glob('/tmp/w/se_%s_*.p'%t) for t in sys.argv[1].split(',')],[]):
    for mi,r in pickle.load(open(f,'rb')):
        for x in r: C.append((x[9],mi,f[-5],list(x[:9])))
C.sort(key=lambda c:-c[0]); C=C[:int(sys.argv[2])]; R=prun([ph(c[3]) for c in C])
for c,r in sorted(zip(C,R),key=lambda z:-z[1]['score'])[:25]: print(int(c[0]),r['score'],r['same'],'main','ace'[c[1]],c[2],'z',round(c[3][0]),[int(v+.5) for v in c[3][3:6]],[round(v) for v in c[3][6:]],'clr',r['clr'][:3],'tot',r['tot'][:3])
