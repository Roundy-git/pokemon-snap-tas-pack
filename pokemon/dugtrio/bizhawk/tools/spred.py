import sys,pickle,glob; sys.path[:0]=['/tmp/w/emu']; from dg import *
S=[]
for f in sorted(sum([glob.glob(a) for a in sys.argv[1:]],[])):
    for i,o in enumerate(pickle.load(open(f,'rb'))):
        A=o[5]; # tick speed from the lock: 2 ticks a draw
        d=np.diff([a[1] for a in A]); b=min((np.median(d),),key=float)*1.0; b=float(np.median(d))
        a0=float(np.median([a[1]-b*(a[0]-1290) for a in A])); cb=(A[-1][2]-A[0][2])/(A[-1][0]-A[0][0]); S.append((a0+.501*b,A[-1][2]+cb*(1290.5-A[-1][0]),b,f,i,o))
print(len(S),'b',sorted(set(round(s[2],5) for s in S))[:12]); print(sorted((round(s[0],4),round(s[1],3)) for s in S)[::6])
pickle.dump(S,open('/srv/bz/spots.p','wb'))
