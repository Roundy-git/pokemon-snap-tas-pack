from luck import *
w=int(sys.argv[1]); t0=time.time(); r=Run('l%d'%w,115); base=pickle.load(open('/srv/bz/bfw/log_b2.p','rb')); k=w; out=[]
while time.time()-t0<92:
    r.start('/srv/bz/w/bfR_b2.State',base); off=6+9*((k//2)%25); ln=(1,2,3,4,5,6,8,11)[(k//50)%8] if k%2 else 0; b=k%2==0; n=0
    # odd k: longer R release; even k: a pester ball thrown away, then R
    while r.blk()!=3 and n<420:
        r.step(('B' if n==off else 'R') if b else ('' if off<=n<off+ln else 'R')); n+=1
    for i in range(4): r.step('R')
    s=r.steps(); a=r.abc(); out.append((k,n,s,{x:(a[x]['q'],a[x]['c']) for x in a},b,off,ln)); k+=4
pickle.dump(out,open('/srv/bz/bfw/seeds%d.p'%w,'wb')); r.e.close()
