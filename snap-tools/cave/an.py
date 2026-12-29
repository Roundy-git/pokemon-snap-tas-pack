import pickle,sys,struct
fl=lambda v:struct.unpack('>f',struct.pack('>I',v))[0]
for t in sys.argv[1:]:
    L=pickle.load(open(f'/tmp/w/{t}.cz','rb')); print(t,len(L),[ (r['f'],round(r['p'],4)) for r in L[::max(1,len(L)//10)]]); st={}
    for r in L:
        now={}
        for o,u,P,Y,g in r['z']:
            k=(o,u[34],u[58]); h=g&1; now[k]=1
            if k not in st: st[k]=h; print(' new',hex(o),'beh',u[34],hex(u[58]),'f',r['f'],'p',round(r['p'],5),'hid',h,'pos',[round(x) for x in P])
            elif st[k]!=h: st[k]=h; print(' FLIP hid',h,'beh',u[34],hex(u[58]),'f',r['f'],'p',round(r['p'],5),'dist',round(fl(u[27]),1),'player',[round(x) for x in r['P']],'pos',[round(x) for x in P])
        for k in list(st):
            if k not in now: del st[k]; print(' gone beh',k[1],hex(k[2]),'f',r['f'],'p',round(r['p'],5))
