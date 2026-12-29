import pickle
L,ram=pickle.load(open('tr.p','rb'))
last={}
for l in L:
    for q in l['p']:
        if q['id']!=60: continue
        k=q['o']; s=(q['beh'],q['anim'])
        if last.get(k)!=s:
            last[k]=s; print(l['f'],'T',l['c']['T'],'blk',l['c']['blk'],'p%.4f'%l['c']['p'],hex(q['o'])[-6:],'beh',q['beh'],'anim',hex(q['anim']),'%.0f %.0f %.0f yaw %.2f at %.1f'%(q['x'],q['y'],q['z'],q['yaw'],q['at']))
    ks={q['o'] for q in l['p'] if q['id']==60}
    for k in list(last):
        if k not in ks: print(l['f'],'gone',hex(k)[-6:]); del last[k]
