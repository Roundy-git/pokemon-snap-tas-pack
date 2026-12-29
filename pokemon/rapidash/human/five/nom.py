from gsc import *
J=[];n=[]
for la in (.2,.3,.4):
  for TL,rel in ((299,297),(300,298),(301,299),(301,300),(302,300)):
    for TR in (295,296,297):
      for p in (1.229,1.236,1.243):
        for K in (316,318): J.append((250,TR,TL,55+TL-rel,K,p+.0008*(K-316),la)); n.append((la,TL,rel,TR))
g=G(J,pits=(-.04,),ny=5,dy=.012); o={}
for a,x in zip(n,g): o[a]=max(x,o.get(a,0))
for la in (.2,.3,.4):
  for TL,rel in ((299,297),(300,298),(301,299),(301,300),(302,300)): print('side',la,'L',TL,'rel',rel,[(TR,o[la,TL,rel,TR]) for TR in (295,296,297)])
