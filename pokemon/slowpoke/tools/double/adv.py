from snipe import *
b=SB('adv','qb_s5.State',secs=560); L=pickle.load(open('qb_s5.pk','rb')); b.load('qb_s5.State',L['log']); s=b.st(); D=L['D']; n=0; pk=0
print('start',s['T'],s['m'],D)
b.press('C_Right' if D['face']!='2' else 'C_Left',2); b.wait(15); n=0
END=int(sys.argv[1])
while s['T']<END:
    b.press('C_Left' if n%2==0 else 'C_Right',2); b.wait(15); n+=1; s=b.st()
    p=b.slow(s,(5836.,-4477.)); q=b.slow(s,D['S'][:2])
    if p['k']!=pk: print(s['T'],round(s['m'],4),'S1',hex(p['k'])[-5:],round(p['t'],1),'S2',q and (hex(q['k'])[-5:],round(q['x'],1),round(q['z'],1)),flush=True); pk=p['k']
if n%2: b.press('C_Right',2); b.wait(15); s=b.st()
print('end',s['T'],s['m'],s['yaw'],q); b.save('qw.State' if 0 else 'qw'); D['face']='2'; pickle.dump(dict(log=list(b.e.log),D=D),open('qw.pk','wb')); b.e.close()
