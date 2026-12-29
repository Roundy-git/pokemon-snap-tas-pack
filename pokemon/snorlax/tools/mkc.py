import json,pickle,sys
P={'N1':{-10:[22,15],-8:[22,-9],-6:[20,0]},'N5':{-10:[9,12]},'N11':{-10:[22,-8],-8:[22,0],-6:[24,0]}}
for t,p in P.items():
    c=pickle.load(open(f'/tmp/w/lin_{t}.p','rb'))['cfg']; c.update(tag='F'+t,plan={str(k):v for k,v in p.items()},sh=1); json.dump(c,open(f'/tmp/w/{t}.json','w'))
