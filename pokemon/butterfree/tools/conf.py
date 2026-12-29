from fast import *
for n in sys.argv[1:]:
    p=pickle.load(open(n+'.p','rb'))[:16]; r=oracle.prun([photo(b[2]) for b in p])
    print(n,[(round(b[0]),x['score'],x['clr'][:3]) for b,x in zip(p,r)][:6],'best real',max(x['score'] for x in r))
