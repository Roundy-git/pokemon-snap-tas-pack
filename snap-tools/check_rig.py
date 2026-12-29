"""Scores known photos with the real game code. python3 check_rig.py [file with 0x3a0-byte photo records ...]"""
import sys,os; sys.path.insert(0,'/tmp/w/emu'); H=os.path.dirname(os.path.abspath(__file__))
import oracle
if __name__=='__main__':
    N=0x3a0; T=[('Meowth save (expect 4490)',oracle.base),('Meowth simulated (expect 4520)',open(H+'/meowth_4520_simulated_photodata.bin','rb').read()[:N])]
    for f in sys.argv[1:]:
        d=open(f,'rb').read(); T+=[('%s #%d'%(os.path.basename(f),i//N),d[i:i+N]) for i in range(0,len(d)-N+1,N) if any(d[i:i+N])]
    for (n,_),r in zip(T,oracle.prun([p for _,p in T])): print(n,r['score'],'same bonus',r['same'],'clear px',r['clr'][:4],'total px',r['tot'][:4])
