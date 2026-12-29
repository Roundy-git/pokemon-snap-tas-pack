from rr import *
from run7 import value
import pickle
def f(a): return value(S,a,[])
n=sys.argv[1]; S=np.frombuffer(pickle.load(open(n+'.p','rb'))[4],cr.SM).copy(); S[0]['p']-=.00014
G=[(t,y,p) for t in range(6284,6302) for y in np.arange(-.505,-.434,.002) for p in np.arange(-.285,-.224,.002)]
with mp.get_context('fork').Pool(2) as po: V=np.array(po.map(f,G,chunksize=100))
pickle.dump((G,V),open('map_%s.pk'%n,'wb')); print(n,len(G),'max %.0f'%V.max(),'over 6600: %d'%(V>6600).sum(),'over 6650:',(V>6650).sum()); k=np.argsort(-V)[:25]; print([(G[i][0],round(G[i][1],3),round(G[i][2],3),round(V[i])) for i in k])
A=np.array(G); print({t:int((V[A[:,0]==t]>6600).sum()) for t in range(6284,6302)})
