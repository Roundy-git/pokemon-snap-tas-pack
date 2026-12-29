import pickle,struct,sys
sys.path.insert(0,'/tmp/w/emu')
L,ram=pickle.load(open('tr.p','rb'))
def mk(R):
    w=lambda a:struct.unpack('>I',R[a&0x7fffff:(a&0x7fffff)+4])[0]; f=lambda a:struct.unpack('>f',R[a&0x7fffff:(a&0x7fffff)+4])[0]; return w,f
w,f=mk(ram[960])
for q in L[15]['p']:
    if q['id']==60:
        p=w(q['u']+0xe8); print(q['beh'],hex(p),[hex(w(p+4*i)) for i in range(6)])
        kind=ram[960][(p&0x7fffff)]; n=struct.unpack('>h',ram[960][(p&0x7fffff)+2:(p&0x7fffff)+4])[0]; pts=w(p+8); par=w(p+16)
        print(' kind',kind,'n',n,'tens',f(p+4),'dur',f(p+12)); 
        for i in range(n+2 if kind else n): print('   ',[round(100*f(pts+12*i+4*k),1) for k in range(3)],end='')
        print('\n  par',[round(f(par+4*i),4) for i in range(n)])
R=ram[2594]
p=open('/srv/bz/w/pw.csv.photos','rb').read()[:0x3a0]
print('head',[round(struct.unpack('>f',p[4*i:4*i+4])[0],3) for i in range(8)])
print([round(v,3) for v in struct.unpack('>80f',p[0x20+24*12:0x20+24*12+320])][:80])
for l in L:
    if l['f']%60==0 or l['f']>2580: print(l['f'],l['c'],[ (q['beh'],round(q['x']),round(q['y']),round(q['z']),round(q['at'],1),round(q['yaw'],2)) for q in l['p'] if q['id']==60],hex(l['seed']),l['lock']>>16) if l['f']>1500 else 0
