import sys,struct; sys.path.insert(0,'/tmp/w/emu'); import oracle
P=open('/srv/bz/w/pw.csv.photos','rb').read()[:0x3a0]
if __name__=='__main__':
    for i in range(6): print(P[0x20+24*i:0x38+24*i].hex(), struct.unpack('>I',P[0x20+24*i:0x24+24*i])[0]>>13&63, oracle.getpk(P,i))
    # pose of each anim: put main with other anims
    ps=[]
    base=struct.unpack('>I',P[0x20:0x24])[0]&~(63<<13)
    for a in range(10):
        for yaw in (0,1.5,3.1):
            p=P[:0x20]+struct.pack('>I',base|a<<13)+P[0x24:]; p=oracle.setpk(p,0,yaw=yaw); ps.append(p)
    for i,r in enumerate(oracle.prun(ps)): print(i//3,i%3,r['score'],r['same'],r['clr'][:4],r['ctr'][:4],(r['score']-r['same'])/2)
