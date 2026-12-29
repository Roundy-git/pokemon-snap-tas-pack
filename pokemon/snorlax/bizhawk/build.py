from nat import *
import pickle
C={}
for i in(0,1,2): C.update(pickle.load(open(f'/tmp/w/bz/n3_{i}.p','rb'))[0])
def fmt(b,x,y):
    n={'DPad_U':0,'DPad_D':1,'DPad_L':2,'DPad_R':3,'Start':4,'Z':5,'B':6,'A':7,'C_Up':8,'C_Down':9,'C_Left':10,'C_Right':11,'L':12,'R':13}; s=['.']*14
    for w in b.split(): s[n[w]]='UDLRSZBAudlrlr'[n[w]]
    return '|..|%5d,%5d,%s|'%(x,y,''.join(s))
def log(k,tail=None):
    m=C[k]; ph=m['F']+m['s']; v=nat(**m)[:ph+1-S0]; return L[:S0]+[fmt(*q) for q in v]+(L[1569:] if tail is None else tail),ph
if __name__=='__main__':
    assert [fmt(*parse(l)) for l in L]==L
    g,ph=log(sys.argv[1]); mkbk2.write('/srv/bz/w/new.bk2',g); print(len(g),'photo frame',ph,g[ph],C[sys.argv[1]])
    open('/srv/bz/w/cfg.lua','w').write('return {out="/srv/bz/w/pn.csv",stop=%d,shots={%s}}'%(len(g)-4,','.join('[%d]=true'%f for f in(1300,1400,ph,ph+10,1600,1750,1900,2050,len(g)-6))))
