import sys,pickle,struct; sys.path[:0]=['/srv/bz','/tmp/w/emu']
import tr
def full(r,pre='/tmp/bk/pre.p',P=1161):
    ev={f:(b.replace('  ',' '),x,y) for f,b,x,y in pickle.load(open(pre,'rb')) if f<P}
    for f,b,x,y in r['log']: ev[f]=(b,x,y)
    out=[];cur=('',0,0); end=max(ev)
    for f in range(end+1): cur=ev.get(f,cur); out.append(cur)
    return out
if __name__=='__main__':
    r=pickle.load(open('/tmp/w/ta1_12.p','rb'))[5]; I=full(r); print(len(I),r['log'][0][:1]); I+=[('',0,0)]*30
    tr.make_bk2('/srv/bz/w/m1.bk2',I); __import__('os').system('chown ubuntu /srv/bz/w/m1.bk2')
    ph,lg=tr.run('/srv/bz/w/m1.State',2008,{'a':[I[f] for f in range(2008,len(I))]},'m1',make=2008,t=130,movie='/srv/bz/w/m1.bk2',shots={'a':{48:'/srv/bz/w/m1a.png'}})
    p=ph['a']; print(p==r['ph'][0],p[:32].hex(),r['ph'][0][:32].hex()); print(len(p))
    for x in lg['a'][:40]: print(x[0],x[1],[round(v,4) for v in tr.view(x[2])],x[3])
