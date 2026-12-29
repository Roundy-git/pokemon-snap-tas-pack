import pickle,glob,collections
c=collections.Counter(); fl=0;n=0;two=0
for f in glob.glob('/tmp/w/rt/t3_*.p'):
    a,ev=pickle.load(open(f,'rb')); s=''.join(e[1] for e in ev if e[1] in 'gA'); c[s]+=1; n+=1
print(n,c); print('throws in runs with 1st A',[len([e for e in pickle.load(open(f,'rb'))[1] if e[1]=='t']) for f in glob.glob('/tmp/w/rt/t3_*.p')][:40])
