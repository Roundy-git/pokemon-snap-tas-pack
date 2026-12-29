import pickle,sys
for t in sys.argv[1:]:
    L=pickle.load(open(f'/tmp/w/{t}.sq','rb')); last={}
    for k,E,P,cur,c,it in L:
        for n,p in P.items():
            if last.get(n)!=(p[3],p[4]) and k>380*0+10 and p[0]<4000: print(t,k,n,[round(x) for x in p[:3]],hex(p[3]),hex(p[4]),'cart',[round(x) for x in E])
            last[n]=(p[3],p[4])
