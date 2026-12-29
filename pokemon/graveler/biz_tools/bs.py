# show/score photos from biz .photos files
import sys; F=sys.argv[1:]; sys.argv=sys.argv[:1]; exec(open('/tmp/w/emu/rsc.py').read().split('T=[];P=[]')[0]); import math
def info(p):
    q=struct.unpack('>6f',p[8:32]); return [round(x,2) for x in q[:3]],round(math.atan2(q[3]-q[0],q[5]-q[2]),4),round(math.asin((q[4]-q[1])/20),4),[round(getpk(p,k)[0],2) for k in range(5)]
if __name__=='__main__':
    P=[]
    for f in F: r=open(f,'rb').read()[:0x3a0]; P.append(sw(r,k0(r)))
    for f,p,x in zip(F,P,prun(P)): print(f.split('/')[-1],*info(p),x['score'],x['same'],x['clr'][:5])
