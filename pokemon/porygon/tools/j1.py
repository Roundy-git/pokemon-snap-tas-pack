exec(open('/tmp/w/drv.py').read(),globals())
def go(tx,tz,pt,thr=3.9860,n=135):
    ld('A80')
    while prog(e)[1]<.88: run(1,'R')
    while sum(prog(e)[:2])<thr: r=aimfar(tx,tz,pt,'R')
    i=info(); p,k,s=pred(i); print('throw',P(),'pred',[round(v) for v in p],k,hex(s),[round(v,2) for v in i[5]])
    stp('R B')
    for j in range(n):
        stp('C_Right' if j%4<2 else '')
        if j in(1,60,115,118,121,124,127,130): print(j,round(sum(prog(e)[:2]),4),items(),pk())
    return pk()
