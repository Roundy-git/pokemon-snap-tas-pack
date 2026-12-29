import pickle,math
L,ram=pickle.load(open('tr.p','rb'))
for l in L:
    if 934<=l['f']<=1620 and (l['f']%20==0 or l['it']) and (l['f']%6==0 or l['f']>1395 and l['f']<1450):
        c=l['c']; E,A=c['eye'],c['at']; print(l['f'],c['T'],'p%.3f lat%.2f'%(c['p'],c['lat']),[round(x) for x in E],'yaw %.2f pit %.2f'%(math.atan2(A[0]-E[0],A[2]-E[2]),math.asin((A[1]-E[1])/20)),[(i['id'],i['st'],[round(x) for x in i['p']]) for i in l['it']],[(q['beh'],round(q['x']),round(q['y']),round(q['z']),hex(q['anim'])[-4:],round(q['at'])) for q in l['p'] if q['beh']<4 and q['id']==60])
