import sys; sys.path.insert(0,'/srv/bz')
from nat import *
import random,pickle
W='/srv/bz/w/hum/'
def lua(v):
    if isinstance(v,dict): return '{'+','.join(('[%d]'%k if isinstance(k,int) else k)+'='+lua(x) for k,x in v.items())+'}'
    if isinstance(v,(list,tuple)): return '{'+','.join(map(lua,v))+'}'
    return '"%s"'%v if isinstance(v,str) else repr(v)
def go(trials,tag,make=None,t=100,movie='/srv/bz/w/rngq/noball.bk2',state=W+'s197.State'):
    d=dict(out=W+tag+'.csv',state=state,trials=trials); 
    if make: d['make']=make; d['state']=W+'s197_%s.State'%tag
    open(W+tag+'.cfg','w').write('return '+lua(d)); os.system(f'cp {W}botn.lua {W}bot_{tag}.lua; chown ubuntu {W} {W}*')
    subprocess.run(['su','ubuntu','-c',f'BZT={W}{tag}.cfg /srv/bz/go.sh {W}bot_{tag}.lua {t} {movie}'])
    R={}
    for l in open(W+tag+'.csv'):
        q=l.strip().split(',')
        if q[1]=='PHOTO': R.setdefault(q[0],{})['p']=bytes.fromhex(q[2])
        elif q[1]=='IN': R.setdefault(q[0],{}).setdefault('in',{})[int(q[2])]=(q[3],int(q[4]),int(q[5]))
        else: R.setdefault(q[0],{})['i']=q[1:]
    return R
def trial(rnd,tag,**k):
    j=lambda s: int(round(rnd.gauss(0,s)))
    f1=474+j(5); f2=f1+62+j(6); f3=f2+62+j(6); c1=1131+j(8)
    d=dict(tag=tag,seed=rnd.randrange(1,2**31),fl=[f1,f2,f3],ap=f3+22+rnd.randrange(0,15),c1=c1,c2=c1+32+j(4),xf=99.0+rnd.gauss(0,2),dr=30+rnd.gauss(0,5),z=140,s=232,x0=358.98,y0=-42.885-3.26,y1=.0465-.0625,q=.772); d.update(k); return d
if __name__=='__main__':
    p=int(sys.argv[1]); rnd=random.Random(50+p); T=[trial(rnd,f'h{p}_{i}') for i in range(int(sys.argv[2]))]
    if p==0: T[0]['shots']={0:W+'cue.png',60:W+'cue60.png',139:W+'cue139.png',231:W+'cue231.png'}
    R=go(T,f'h{p}'); pickle.dump((T,R),open(f'/tmp/w/bz/hum_{p}.p','wb'))
    for t in T: r=R.get(t['tag'],{}); print(t['tag'],r.get('i'),info(r['p']) if r.get('i') and r['i'][0]=='SHOT' else '')
