from ev import *; import shutil,time,sys
if not os.path.exists('/tmp/w/stN.st'):
    one(dict(tag='msn',hold=0,end=2300,save={"2100":"stN.st"},blkend=9)); shutil.copy('/tmp/w/emu/run_msn/state/stN.st','/tmp/w/stN.st')
    L,e=pickle.load(open('/tmp/w/rt/msn.p','rb')); r=[x for x in L if x['f']==2100][0]; pickle.dump((r['i'],r['s'],r['ls'],r['mt']),open('/tmp/w/stN.idx','wb')); print(r)
    print([ (x['ls'],round(x['mt'],3)) for x in L if x['f']>2050][::20])
