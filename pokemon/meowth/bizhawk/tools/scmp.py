import pickle,sys,math; sys.path.insert(0,'/tmp/w/emu')
from oracle import prun
import glob
N={0x801949a0:'idle',0x801906a0:'walk',0x80191ae0:'run',0x80192c20:'greet',0x8019c270:'hitP',0x80195a70:'down',0x80197a00:'getup',0x8019a950:'eat',0x80196070:'DANCE'}
B=pickle.load(open('seed_base.p','rb'))[0]; bt={t[0]:t for t in B['T']}
RR=[r for f in sorted(glob.glob('seed_*.p')) for r in pickle.load(open(f,'rb'))]
sc=prun([r['ph'] for r in RR])
for r,s in zip(RR,sc):
    T={t[0]:t for t in r['T']}; common=[f for f in T if f in bt]; dv=next((f for f in common if max(abs(a-b) for a,b in zip(T[f][2],bt[f][2]))>.01),None)
    print('seed',r['seed'],'score',s['score'],s['same'],s['clr'][:3],s['tot'][:3],'cart first differs at frame',dv)
    for f in(1300,1377,1510,1817,1992,2054):
        if f in T: t=T[f]; print('  ',f,'step',t[1],'cart',[round(v,1) for v in t[2]],[(i,[round(v) for v in P],n,N.get(u,hex(u))) for i,P,Y,n,u in t[4]])
