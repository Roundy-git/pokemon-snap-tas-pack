from drv import *
st=sys.argv[1]; d=D('f1'+sys.argv[2],st,secs=110); out={}
for n in map(int,sys.argv[2].split(',')):
    d.load(st); T=[]
    while d.k<460:
        d.step('' if 190<=d.k<190+n or d.k>250 else 'R'); Z=[q for q in d.P if q["o"]&0xfffff==0x270]
        if not Z: break
        q=Z[0]; T.append((d.k,q['anim']&0xffff,q['at'],q['x'],q['y'],q['z'],q['yaw']))
    out[n]=T; g=lambda k:([t for t in T if t[0]==k] or [(0,0,0,0,0,0)])[0]
    print(n,[(k,hex(g(k)[1]),round(g(k)[3]),round(g(k)[4]),round(g(k)[5])) for k in (228,300,349,430,455)],flush=True)
pickle.dump(out,open('f1_%s.p'%sys.argv[2],'wb')); d.e.close()
