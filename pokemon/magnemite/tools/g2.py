from lib2 import *
def run(tag,src,btn,out):
    e=Biz(tag); e.load(S+src); o=[]; t0=time.time()
    while time.time()-t0<55:
        e.step(btn); s=st(e)
        if s['k']!=5: 
            if o: break
            continue
        if e.n%4==0: o.append((s,[(k,getpos(e,m)) for k,m in raw(e).items()],e.w(0x8004A9F4)))
        if s['p']>.99: break
    pickle.dump(o,open(out,'wb')); print(tag,len(o)); 
    for x in o[::max(1,len(o)//28)]: print(x[0]['ls'],round(x[0]['p'],4),round(x[0]['c'],3),[round(v) for v in x[0]['eye']],[[round(v) for v in q[1]] for q in x[1]])
    e.close()
run('g2','n_5_01.State','R','g2.p')
