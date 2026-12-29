import pickle,struct
R,C=pickle.load(open('/srv/bz/bfw/ram.p','rb'))
def g(a,n):
    a|=0x80000000
    return R[a-0x80130000:a-0x80130000+n] if a<0x80138000 else C[a-0x802C0000:a-0x802C0000+n]
P={'a0':(0x801332cc,0),'p1':(0x80133c50,2),'p2':(0x80133dd4,2),'A':(0x8013438c,4),'B':(0x801344c8,4),'C':(0x8013464c,4)}
if __name__=='__main__':
    for k,(p,b) in P.items():
        d=g(p,0x18); ty,n=struct.unpack('>Bxh',d[:4]); u4,pts,dur,par,spd=struct.unpack('>fIfII',d[4:])
        print(k,'type',ty,'n',n,'u4',u4,'dur',dur,hex(pts),hex(par),hex(spd))
        m=n+2 if ty==3 else n
        print('   ',[[round(100*x) for x in struct.unpack('>3f',g(pts+12*i,12))] for i in range(m)]); print('   par',[round(x,3) for x in struct.unpack('>%df'%n,g(par,4*n))])
    print('handlers CCD60'); 
    for i in range(5): print('  ',g(0x802CCD60+16*i,16).hex())
    print('anims',[g(0x802CCD24+20*i,20).hex() for i in range(3)]); print('init',g(0x802CCDA4,0x34).hex())
