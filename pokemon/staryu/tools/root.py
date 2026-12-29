from rl import *
import pickle
e=Biz('root',movie='/srv/bz/w/orig.bk2',secs=500); e.step(); menu(e,5); lb=None
while True:
    e.step('A' if 230<=e.n<=290 and e.n%6==0 else '')
    if e.n%300==0: print(e.n,flush=True)
    if e.n%2 or not e.w(0x80366BAC): continue
    b=e.w(e.w(0x80366BAC))
    if b==3: break
print('b3 at',e.n,len(e.log),cart(e)['T'],e.log[:3]); L0=list(e.log); P=pickle.load(open('P3z1.p','rb')); X=pickle.load(open('X_i4.p','rb')); print(len(P['log']),P['log'][:3],P['log'][-4:],P['T'],len(X['I']))
e.save('/srv/bz/w/root3.State'); pickle.dump(L0,open('root3.p','wb')); e.close()
