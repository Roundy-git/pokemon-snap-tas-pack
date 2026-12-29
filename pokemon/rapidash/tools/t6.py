from drv import *
tag,X,Z,Tc,st,run=sys.argv[1],*map(int,sys.argv[2:5]),sys.argv[5],sys.argv[6]; d=D('t6'+tag,st,secs=100); d.lt=d.k-2
if run!='R': run=''
kr=int(sys.argv[7]); hi=len(sys.argv)>8
while d.k<kr: d.steer(.46,-.2,'R',mx=72,gain=400)
C=throw(d,X,Z,Tc,mx=60,late=40,tol=.05,run=run,high=hi)
if C:
    d.save('C6'+tag)
    while d.k<305: d.step('R'); (d.k%10==0) and print(d.k,'%.3f'%(d.c['blk']+d.c['p']),[round(q['pp']) for q in d.P if q['beh']==1])
    print(d.info()); print(d.ev[-8:])
d.e.close()
