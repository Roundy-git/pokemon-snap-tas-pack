from ra2 import *
def mfirst(P):
    w=[P[0x20+24*i:0x38+24*i] for i in range(12)]; j=[i for i in range(12) if struct.unpack('>I',w[i][:4])[0]==0x1e04036][0]; w=[w[j]]+w[:j]+w[j+1:]
    return P[:0x20]+b''.join(w)+P[0x20+288:]
def grid(P,y,p,w=.035,rn=3):
    P=mfirst(P); best=(0,); al=[]
    for it in range(rn):
        A=[(y+w*a/4,p+w*b/4) for a in range(-4,5) for b in range(-4,5)]; O=oracle.prun([mk(P,*a) for a in A],n=4)
        for a,o in zip(A,O):
            if o['ctr'][0]>=4 or (o['ctr'][0]>0 and o['ctr'][0]>=max(o['ctr'][1:4])):
                al.append((o['score'],*a)); 
                if o['score']>best[0]: best=(o['score'],*a,o['clr'][:4],o['tot'][:4],o['ctr'][:3])
        y,p=best[1:3] if best[0] else (y,p); w*=.4
    return best,al
if __name__=='__main__':
    for f,i in eval(sys.argv[1]):
        r=pickle.load(open(f,'rb'))[i]; b,al=grid(r[3],1.765,.545); al.sort(reverse=True); print(f,i,r[0],'p %.4f'%r[7],b,'n>=%d:'%(b[0]-30),sum(a[0]>=b[0]-30 for a in al),flush=True)
