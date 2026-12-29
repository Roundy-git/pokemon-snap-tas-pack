from lib import *; import glob,os
e=Biz('stt'); e.step(); R=[]
for f in sorted(glob.glob('/srv/bz/w/*.State')):
    e.load(f); 
    try:
        b=e.w(e.w(0x80366BAC)); o=(500,4000) if b==1 else (0,0)
        R.append((e.w(0x80040CF4),os.path.basename(f),round(b+e.rf(0x80366BA4),4),[(q['beh'],'GM'[q['id']-88],round(q['x']+o[0]),round(q['z']+o[1]),round(q['yaw'],2),'hid' if q['fl'] else '','nh%d'%(q['nh'])) for q in pokes(e)]))
    except Exception as x: print(f,x)
for r in sorted(R): print(*r)
e.close()
