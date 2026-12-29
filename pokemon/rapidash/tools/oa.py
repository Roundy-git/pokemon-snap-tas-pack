from ph import *
# optimise aim on real photo records: oa.py file w rounds
def rot(b,y,p):
    E=struct.unpack('>3f',b[8:20]); return setf(b,8,*E,E[0]+20*math.sin(y)*math.cos(p),E[1]+20*math.sin(p),E[2]+20*math.cos(y)*math.cos(p))
def info(b): return [(round(struct.unpack('>f',b[0x24+24*i:0x28+24*i])[0],1),*[round(v) for v in struct.unpack('>3f',b[0x28+24*i:0x34+24*i])]) for i in range(5)]
if __name__=='__main__':
    R=[]
    for f in sys.argv[1].split(','): R+=pickle.load(open(f,'rb'))
    w=float(sys.argv[2]); B=[(0,-3.075,.122)]*len(R)
    for r in range(int(sys.argv[3])):
        J=[(i,B[i][1]+w*a/3,B[i][2]+w*.6*b/2) for i in range(len(R)) for a in range(-3,4) for b in (-2,-1,0,1,2)]
        for (i,y,p),o in zip(J,prun([rot(R[i],y,p) for i,y,p in J],n=3)):
            if o['score']>B[i][0]: B[i]=(o['score'],y,p,o['same'],o['clr'][:5],o['tot'][:5])
        w*=.35
    for i,b in enumerate(B): print(i,b,info(R[i])[:1],[round(v,1) for v in struct.unpack('>3f',R[i][8:20])])
