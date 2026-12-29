from cs import *
LG=pickle.load(open('sl.p','rb'))
for i in list(range(1,5))+list(range(100,104))+list(range(480,484)):
    q=LG[i]; M=[np.float32(f(x)) for x in q['M'][:12]]; s=[np.float32(f(x)) for x in q['sc']]; ns=[np.float32(f(x)) for x in q['ns']]
    a=s[0]+(ns[0]-s[0])*M[0]; a2=(s[1]-s[0])*M[1]+s[0]; print(q['blk'],M[9]/M[10],a,s,ns,M[10]*a==M[9],[hex(x) for x in q['k'][0,8][1]])
