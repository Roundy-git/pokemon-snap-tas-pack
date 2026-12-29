from ctl import *
k=int(sys.argv[1]); e=Biz('p%d'%k)
for _ in range(10): e.step()
def B(i,ev):
    for a,b in ev:
        if a<=i<a+3: return b
    return ''
for name,tt in eval(sys.argv[2])[k::3]:
    e.load('/srv/bz/w/v5M.State'); i=0; pp=[]
    ev=[(18,'B'),(175,'B')]+tt
    while e.w(0x80040CF4)<3030:
        e.step(B(i,ev)); i+=1
    S=st(e); print(k,name,i,hex(lite(e)['s']),'p',round(S['p'],4),round(S['lat'],3),'v',[round(z,2) for z in view(S)],flush=True)
    e.save('/srv/bz/w/c_%s.State'%name)
e.close()
