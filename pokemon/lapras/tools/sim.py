import subprocess,json,pickle,sys,os
from concurrent.futures import ThreadPoolExecutor
P0,P1,P2=0x802CCDFC,0x802CCE00,0x802CCE04
def one(a):
    a=dict(dict(load='b0.st',hold=4096,end=9000,blkend=7,mpoke=[[.5,P0,1],[3.508,P1,1],[3.508,P2,1]],quiet=1),**a)
    subprocess.run(['xvfb-run','-a','python3','/srv/lp/rd.py',json.dumps(a)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=600)
    return pickle.load(open('/tmp/w/rt/%s.p'%a['tag'],'rb'))
def many(A,n=4):
    with ThreadPoolExecutor(n) as x: return list(x.map(one,A))
def summ(L,ev):
    bl={x[1]:(x[3],x[4]) for x in ev if x[0]=='blk'}; r={}
    ro=[(x[1],x[2],x[4],x[5],x[6]) for x in ev if x[0]=='lap']
    return bl,ro
