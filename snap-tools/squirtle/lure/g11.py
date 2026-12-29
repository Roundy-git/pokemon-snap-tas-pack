from g2 import go
import pickle,struct,sys
from oraclev import prun
def ok(p): return p[0]>>1==5 and struct.unpack('>f',p[8:12])[0]!=0
def score(tags,top=8):
    ph=[];me=[]
    for t in tags:
        try: q=pickle.load(open(f'/tmp/w/{t}.ph','rb'))
        except Exception as x: print(t,x); continue
        v=[(i,p) for i,p in enumerate(q) if ok(p)]; 
        for i,p in v: ph.append(p); me.append((t,i))
    print('photos',len(ph)); r=prun(ph); O=sorted(range(len(r)),key=lambda i:-r[i]['score'])
    for i in O[:top]: print(r[i]['score'],'same',r[i]['same'],me[i],'px',r[i]['px'][:7],'clr',r[i]['clr'][:7],'tot',r[i]['tot'][:7])
    return ph,me,r
if __name__=='__main__':
    js=[dict(tag=f'w{i}',step=600,photo=pk,flute=fl,lureend=pk,end=970,pr=60,**{'from':f}) for i,(f,pk,fl) in enumerate([('V1',850,850),('V1',820,822),('V5',830,832),('V1',870,None)])]
    go(js); ph,me,r=score([j['tag'] for j in js],14); pickle.dump((ph,me,r),open('/tmp/w/w.p','wb'))
