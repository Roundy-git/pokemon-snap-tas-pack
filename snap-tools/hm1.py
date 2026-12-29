from hm import *; import pickle,collections
print(idx,wp); 
for P in((-1921,897),(-2089,1313),(-450,160),(-1770,671),(-1907,771)): print(P,ground(*P) and (round(ground(*P)[0]),hex(ground(*P)[1])))
L=pickle.load(open('/tmp/w/log3.p','rb')); tr=[s['eye'] for s in L if s['blk'] is None and 178<=s['f']<800]
m2=[q['P'] for s in L if 178<=s['f']<800 for q in s['p'] if hex(q['obj']).endswith('04830')]
xs=range(-2400,100,30); zs=range(1300,-200,-40)
tt={(round((p[0]+2400)/30),round((1300-p[2])/40)) for p in tr}; mm={(round((p[0]+2400)/30),round((1300-p[2])/40)) for p in m2}
types=collections.Counter()
print('x from -2400 step 30; #=blocked .=walkable T=track 2=M2 path B=landing spot')
for j,z in enumerate(zs):
    s=''
    for i,x in enumerate(xs):
        g=ground(x,z); types[hex(g[1])]+=1 if g else 0
        c='#' if g[1] in BAD else '.'
        if (i,j) in tt: c='T' if c=='.' else 't'
        if (i,j) in mm: c='2'
        if (i,j)==(round((-1921+2400)/30),round((1300-897)/40)): c='B'
        s+=c
    print('%5d '%z+s)
print(types)
