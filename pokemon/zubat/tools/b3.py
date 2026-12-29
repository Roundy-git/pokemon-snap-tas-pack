from lib2 import *
# from hr state: stall patterns until LOW
S=sys.argv[1]; e=start('b3',S); e.watch=True; base=pickle.load(open(S+'.log','rb'))
seqs={'LR':[('C_Left',18),('C_Right',18)],'LRL':[('C_Left',18),('C_Right',18),('C_Left',18)],'LLR':[('C_Left',18),('C_Left',18),('C_Right',18)],'LLRR':[('C_Left',18),('C_Left',18),('C_Right',18),('C_Right',18)]}
for w in (0,2,4):
  for k,q in seqs.items():
    lo(e,S); e.go(); e.sp={'HL':0,'HR':0}; e.go('',w); t=e.st()['T']; o=None
    for b,g in q:
        e.go(b,2); e.go('',g-2)
        if 'LOW' in e.sp and o is None: o=b
    while 'LOW' not in e.sp and len(e.log)<150: e.go()
    s=e.st(); e.save('/srv/bz/w/lo_%s%d.State'%(k,w)); pickle.dump(base+e.log,open('lo_%s%d.log'%(k,w),'wb'))
    print(k,w,'LOW',e.sp['LOW'],'end T',s['T'],'z',round(s['z']),'dir',round(ang(cam(e))[0],2),flush=True)
e.close()
