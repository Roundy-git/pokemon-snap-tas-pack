import pickle,sys
R=pickle.load(open('/srv/arc/icyrec.p','rb')); a,b,s=map(int,sys.argv[1:4])
O=(-10000,3000)
for i,c in R:
    if a<=i<b and (i-a)%s==0 and c.get('mons') is not None:
        print(i,c['T'],c['blk'],round(c['m'],4),round(c['lat'],2),[round(x) for x in c.get('eye',[])],'M',[(m['id'],round(m['x']-O[0]),round(m['z']-O[1]),round(m['y']),round(m['yaw'],2),hex(m['an'])[-5:] if isinstance(m['an'],int) else m['an'],round(m['at'],1)) for m in c['mons']],'I',[(hex(q['id']),q['st'],round(q['p'][0]-O[0]),round(q['p'][1]),round(q['p'][2]-O[1])) for q in c['items']])
