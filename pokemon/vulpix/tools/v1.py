import pickle,sys
L=pickle.load(open(sys.argv[1],'rb')); an=['idle','walk','run','hit','fall','lie','getup','eat']; pr={}; 
its={}
for r in L:
    for i in r['items']:
        k=(i['o']); s=(i['st'],); 
        if its.get(k)!=s: print('T',r['T'],'item',hex(k)[-5:],i['id'],'st',i['st'],[round(x,1) for x in i['p']],[round(x,1) for x in i['v']]); its[k]=s
    for j,m in enumerate(sorted(r['mons'],key=lambda m:m['o'])):
        s=(m['an'],m['tg'],hex(m['ap'])[-5:],m['pf']>>0&0xffff); q=pr.get(m['o'])
        if q is None or q[0]!=s: print('T',r['T'],'V%d'%j,an[m['an']],'tg %x'%m['tg'],'pf %x'%m['pf'],'ap',hex(m['ap'])[-5:],'at %.2f'%m['at'],'(%.2f %.2f %.2f) yaw %.4f'%(m['x'],m['y'],m['z'],m['yaw']),'pd %.1f'%m['pd'],'cnt',m['cnt'],'| prev','' if q is None else 'T%d at %.2f (%.2f %.2f) %.4f'%q[1:])
        pr[m['o']]=(s,r['T'],m['at'],m['x'],m['z'],m['yaw'])
