from arm1 import *
P,r=pickle.load(open('/tmp/w/arm1.p','rb'))
def masks(a,z,k):
    Z=np.frombuffer(z,'>u2').reshape(26,48,64); cur=Z[1];p=Z[2+k];b=Z[14+k]
    has=p!=0xfffc; clr=has&(p==cur)&(b!=cur); return has,clr,Z[0],cur,p
if __name__=='__main__':
    for i,k in((0,3),(2,3),(11,2)):
        h,c,im,_,_=masks(*r[i],k); print(i,h.sum(),c.sum(),'edge cols has',h[:,58:].sum(0),'clr',c[:,58:].sum(0))
        for y in range(48): print(''.join('#' if c[y,x] else 'o' if h[y,x] else '.' for x in range(64)))
