import pickle
N=('',0,0); P=lambda f:pickle.load(open(f,'rb'))
s3=[r for r in P('/tmp/sy/s3b.p') if r[:3]==(148,0,169)][0]
parts=[P('k3a.log'),[N]*554,[N]*1173,P('/srv/bz/w/Fd.log'),P('/srv/bz/w/X161.log'),s3[4]]
print([len(p) for p in parts],sum(map(len,parts)))
pickle.dump((parts,s3[-1]),open('/tmp/sy/parts1.p','wb'))
if __name__=='__main__':
    for p in parts[3:]: print(' '.join('%s%d,%d'%(b+':' if b else '',x,y) for b,x,y in p)); print()
