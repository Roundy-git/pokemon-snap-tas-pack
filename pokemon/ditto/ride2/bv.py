from aim import *; import s3; s3.SM=0
t=sys.argv[1]; w=wb(open('st/w_%s.wb'%t,'rb').read()); w.nrand=0; b=int(open('st/back_%s'%t).read()); o=[]
for T in (b-2,b,b+2):
    zz=runa(w,[(0,0,0)]*T); g=geo(zz); C.memmove(C.byref(zz.c,St.eye.offset),(fl*3)(*zz.cam[0]),12); s3.SM=1; r=val(zz,C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value,True); o.append((T,round(r[0])))
print(o,[round(v.at,1) for v in w.v])
