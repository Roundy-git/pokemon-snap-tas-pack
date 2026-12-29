from lib import *
def draws(a,b,m=20000):
    n=0
    while a!=b and n<m: a=(a*0x343FD+0x269EC3)&0xffffffff; n+=1
    return n if n<m else -1
if __name__=='__main__':
    e=Biz('rng'); e.step(); e.load('/srv/bz/w/n200.State'); e.step(); s=e.w(SEED); T=e.w(0x80040CF4); L=[]; import collections
    st={}
    while T<1300:
        e.step(); T=e.w(0x80040CF4); s2=e.w(SEED); d=draws(s,s2); s=s2; L.append((T,d))
        P=pokes(e)
        for q in P:
            k=q['beh']; c=(q['anim'],q['proc']!=0,q['fl'])
            if st.get(k)!=c: st[k]=c; print('T',T,'beh',k,'id',q['id'],'%x'%q['anim'],'walk',q['proc']!=0,'hid',q['fl'],'pos %.0f %.0f %.0f yaw %.2f at %.1f'%(q['x'],q['y'],q['z'],q['yaw'],q['at']),'draw',d,flush=True)
        if T==620: e.shot('/srv/bz/w/r620.png')
    e.close()
    for i in range(0,len(L),50): print(L[i][0],[d for _,d in L[i:i+50]])
