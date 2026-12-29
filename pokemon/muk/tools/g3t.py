from p5 import *
c=C3('g3t',{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.load(pickle.load(open('prew1.p','rb'))); w=c.w[3]
W=lambda a:(a+math.pi)%(2*math.pi)-math.pi
def F3i(x,z,y): cd=math.atan2(-522-x,3790-z); e=abs(W(y-cd)); return F3(x,z,y)-(300 if e>.24 else 0)
def tree(name,ps0,T0,D):
    L=[(T0,ps0,'',0)]; seen=set(); out=[]
    while L:
        T,ps,path,d=L.pop(0)
        for ch in range(3):
            b=None
            for n in range(6,145,6):
                k,v=w.walk(ps,ch,n); v=tuple(map(float,v)); f=F3i(*v)
                if b is None or f>b[0]: b=(f,n,v)
                if k<n: break
            out.append((round(b[0]),T+b[1]-T0,path+str(ch)+'@%d'%b[1],[round(q,2) for q in b[2]]))
            k,v=w.walk(ps,ch,144); v=tuple(map(float,v)); s=(round(v[0]/8),round(v[1]/8),round(W(v[2])*4))
            if d<D and s not in seen: seen.add(s); L.append((T+k+72,v,path+str(ch)+' ',d+1))
    out.sort(key=lambda r:(-r[0],r[1])); print(name,len(out))
    for r in out[:14]: print('  ',r)
    e=sorted([r for r in out if r[0]>-35],key=lambda r:r[1])[:8]; print('  earliest good',e)
tree('prew1',(-254.86,2896.66,2.127),0,3); tree('y3',tuple(map(float,(-220,2931,0))),0,1)
t,q=P5(c).cur(3); print(t,q)
c.load(pickle.load(open('y3.p','rb'))); t,q=P5(c).cur(3); print('y3',c.T(),t,q); tree('y3',tuple(q),t-c.T(),4); c.e.close()
