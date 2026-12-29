from al import *
for f,i in (('au_h2.p',1),('au_h2.p',0),('au_h0.p',2),('au_h0.p',4),('au_h2.p',4)):
    r=pickle.load(open(f,'rb'))[i]; P=r[3]; o=oracle.prun([P],n=1)[0]
    w=[struct.unpack('>I5f',P[0x20+24*i:0x38+24*i]) for i in range(12)]
    print(r[0],r[6],o['score'],o['same']); 
    for a,c,t,x in zip(w,o['clr'],o['tot'],o['ctr']): 
        if a[0]!=0xfff80000: print('   ',hex(a[0]),[round(v,1) for v in a[1:]],c,t,x)
