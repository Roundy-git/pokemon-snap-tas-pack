from lib2 import *
S=sys.argv[1]; e=start('b11'+S,'pre'); e.watch=True; B=pickle.load(open('pre.log','rb')); LG=pickle.load(open(S+'.log','rb'))[len(B):]
M=dict(L='C_Left',R='C_Right',U='C_Up',D='C_Down'); print(S,len(LG),LG[-8:],LG[0],flush=True)
def rep(l): 
    for r in l: e.go(*( (r[0],1,r[1],r[2]) if isinstance(r,(tuple,list)) else (r,)))
for cut in (0,2,4):
    lo(e,'pre'); KEY.clear(); rep(LG[:len(LG)-cut]); e.save('/srv/bz/w/c%s.State'%S); l0=list(e.log); s0=dict(e.sp)
    for seq in ('LLR','DR','DDR','LLUR'):
        lo(e,'c'+S); e.go(); e.sp=dict(s0); tr=[]
        for c in seq:
            e.go(M[c],2); z=e.st()['z']; n=0; st=0
            # wait until moving again (z changes) then 0 extra
            e.go('',14)
            while n<30:
                z1=e.st()['z']; e.go(); n+=1
                if abs(e.st()['z']-z1)>.5: break
            if e.n%2: e.go()
            tr.append((round(e.st()['z'],1),n+16,round(math.degrees(ang(cam(e))[0]))))
        while 'LOW' not in e.sp and len(e.log)<300: e.go()
        a=[e.sp.get(k,(0,))[0] for k in('HL','HR','LOW')]; n='D_%s_%d%s'%(S,cut,seq)
        e.save('/srv/bz/w/%s.State'%n); pickle.dump(B+l0+e.log[1:],open(n+'.log','wb'))
        print(n,'g',a[0],a[1]-a[0],a[2]-a[1],tr,flush=True)
e.close()
