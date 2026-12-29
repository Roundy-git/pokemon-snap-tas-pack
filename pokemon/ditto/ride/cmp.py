# cmp.py state0 tag : replay the recorded inputs of tag from state0, print game vs simulator (time of every Pokemon)
from ds import *
def run(n,tag,every=1,lo=0,hi=9999,upd=True):
    I,_,_=pickle_load(tag); g=G('cm'+tag,110); g.load(n); k=len(g.inp); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; ZE={w.c.t:cpw(w)}; prev=None; rows=[]
    for b,x,y in I[k:]:
        m=g.step(b,x,y)
        if m==0: continue
        rows.append((g.z.t,round(g.last,2),gsc(g),[(i['id'],i['st'],[round(q) for q in i['p']]) for i in g.items()]))
    g.e.close(); return rows,w
if __name__=='__main__':
    rows,w=run(sys.argv[1],sys.argv[2]); pickle.dump(rows,open('cmp_%s.p'%sys.argv[2],'wb'))
    p=None
    for r in rows:
        if r[1]<.02:
            k=[(q[3],) for q in r[2]]
            if k!=p: print(r[0]-w.c.t,r[2],[i for i in r[3]])
            p=k
