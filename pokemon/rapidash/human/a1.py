from hm import *
def tr(h,k1,x,y,ks=7,aft=0):
    h.load()
    while h.k<k1: h.step('',x if h.k<ks else 0,y if h.k<ks else 0)
    h.step('A',x*aft,y*aft); h.step('A',x*aft,y*aft); am=aimof(h)
    while h.k<92:
        h.step('R')
        c=[v for v in h.ev if v[1]==P2 and v[2]==5]
        if c: return c[0][0],am
    return 99,am
if __name__=='__main__':
    h=H('a1'+sys.argv[1]); T=time.time(); J=eval(sys.argv[2])
    for j in J:
        r=tr(h,*j); print(j,r[0],'%.2f %.2f'%r[1],flush=True)
        if time.time()-T>75: break
    h.e.close(); print('%.0f'%(time.time()-T))
