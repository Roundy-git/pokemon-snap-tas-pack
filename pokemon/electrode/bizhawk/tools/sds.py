import sys; sys.path.insert(0,'/tmp/w'); from base0 import *
def stops(tr):
    S=[];a=0
    for i in range(1,len(tr)+1):
        if i==len(tr) or tr[i][1]!=tr[a][1]:
            if tr[i-1][0]-tr[a][0]>40 and tr[a][1]>0: S.append((tr[a][1],tr[a][0],tr[i-1][0]))
            a=i
    return S
for s in sys.argv[1:]:
    o=pickle.load(open('/tmp/w/bz/sd_%s.p'%s,'rb')); P=[o['ph'][0]]+([o['go']['ph'][-1]] if o.get('go') and o['go']['ph'] else []); R=prun(P)
    print(s,o['seeds'],'\n  stops',stops(o['tr']),'\n ',[(x['score'],x['same'],x['clr'][:4],[round(v,2) for v in struct.unpack('>6f',p[8:32])],[round(getpk(p,j)[0],1) for j in range(4)]) for x,p in zip(R,P)])
