# vo.py w tag idx:st dn1 list-of-offsets : same ride, slightly different aim
import sys,os; Q=sys.argv; sys.argv=['live.py','v'+Q[1],Q[2]]
src=open('/tmp/cl/live.py').read().split("if __name__=='__main__':")[0]; exec(src)
sys.path.insert(0,'/srv/bz/score'); from score import prun; import struct
idx,st=Q[3].split(':'); s,(p,r),m,d,v=pickle.load(open('/tmp/sh/s/RP2_%s.p'%Q[2],'rb'))[int(idx)]; p=list(p); p[7]+=int(Q[4]); NP=r['n']-len(r['rows'])+m+1; g=G1('vo'+Q[1],110); t0=time.time()
for i,o in enumerate(eval(Q[5])):
    if time.time()-t0>70: break
    S.tail2.__globals__['HOLD']=o[2] if len(o)>2 else 2
    rows,info,used=live(g,st,p,NP,(v[6]+o[0],v[7]+o[1]),adt=1); b=photo(g); sc=prun([b],n=1)[0]; f=struct.unpack('>8f',b[:32]); t=[f[5+j]-f[2+j] for j in range(3)]; vw=(round(math.atan2(t[0],t[2]),4),round(math.asin(t[1]/math.sqrt(sum(x*x for x in t))),4))
    print('GAME',sc['score'],sc['same'],'view',vw,'offset',o,'tail',[round(a) for a in info['tail'][1]],[round(float(a),4) for a in info['tail'][0]],flush=True); pickle.dump(dict(b=b,p=p,r=r,m=m,d=d,v=v,inp=list(g.inp),st=st,sc=sc,rows=rows,info=info,used=used),open('/tmp/cl/st/vo_%s%s_%s_%s_%d.x'%(Q[2],idx,Q[4],Q[1],i),'wb'))
g.e.close()
