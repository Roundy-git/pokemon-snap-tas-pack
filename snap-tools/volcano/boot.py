import sys,json,time; from emu import *
# sched: list of [frame,dur,btn]; args json
a=json.loads(sys.argv[1]); tag=a['tag']; S=0x80040F40
R=E+'run_'+tag+'/save/'; os.makedirs(R,exist_ok=True)
d=np.frombuffer(open('/tmp/w/roundy_save.fla','rb').read(),'>u4').astype('<u4').tobytes()
e=Emu('/tmp/w/snap.z64',tag); 
for n in a.get('fla',['Pokemon Snap (U) [!].fla','POKEMON SNAP.fla']): open(R+n,'wb').write(d)
last=[None]; t0=time.time(); os.makedirs('/tmp/w/sh',exist_ok=True)
def cb(e):
    if e.f==2 and a.get('load'): e.load(a['load'])
    b=0
    for f,n,k in a['sched']:
        if f<=e.f<f+n: b|=k
    e.btn.value=b
    s=e.w(S)
    if s!=last[0] and not a.get('noseed'): 
        if a.get('v') : print(e.f,hex(s))
        last[0]=s
    if e.f in a.get('shots',[]) or (a.get('every') and e.f%a['every']==0): e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
    if str(e.f) in a.get('save',{}): e.save(a['save'][str(e.f)])
    if e.f>=a['end']: print('seed',hex(e.w(S)),time.time()-t0,flush=True); e.stop()
e.run(cb)
