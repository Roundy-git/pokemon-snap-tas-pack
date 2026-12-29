from lib2 import *
e=start('ld','start'); L=pickle.load(open('b78.log','rb')); e.go() if 0 else 0
prev=None; k=0
for i,x in enumerate(L):
    e.step(*x)
    if i%4==0 or 1:
        b=(e.w(0x80366BAC),e.w(e.w(0x80366BAC)))
        if b!=prev: print(i,'block',[hex(v) for v in b],'T',e.w(0x80040CF4),round(e.rf(0x80366BA4),4),flush=True); prev=b
    if i%20==0 and i>2000:
        P=pokes(e); s=sorted((z['beh'],z['fl'],round(z['at'],1)) for z in P); 
        if s and k<6: k+=1; print(i,e.w(0x80040CF4),s,[(round(z['at'])-2*e.w(0x80040CF4))%64 for z in P],flush=True)
P=pokes(e); print(len(L),e.w(0x80040CF4),[(z['beh'],z['fl'],round(z['at'],1),(round(z['at'])-2*e.w(0x80040CF4))%64) for z in P]); e.close()
