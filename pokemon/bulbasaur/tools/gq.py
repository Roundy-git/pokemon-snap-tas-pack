from gr import *
if __name__=='__main__':
    m,T=sys.argv[1],int(sys.argv[2]); f=min(pickle.load(open('log_p%ss.p'%m,'rb')),key=lambda f:abs(f['T']-T)); print(f['T'],f['c']['eye'][1]); Q=eval(sys.argv[3]); LL=[.02,.06,.1,.14,.18,.22,.27]
    with mp.Pool(4) as p: r=p.map(g,[(m,f,q,l) for l in LL for q in Q],1)
    print('lat\\q',Q)
    for i,l in enumerate(LL): print(l,[round(a[0]) for a in r[i*len(Q):(i+1)*len(Q)]])
