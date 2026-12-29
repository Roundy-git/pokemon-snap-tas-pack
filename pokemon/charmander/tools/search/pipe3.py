import subprocess,pickle,os,sys,time,glob,re,shutil,random
# pipe2.py LANE MINS NEED : pick a real sixth-apple group -> lot9 (precise last throws, rated in the game) -> photo sweeps of the best; now and then a new sixth apple (run7)
lane,mins,need=int(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; t0=time.time(); it=0; rng=random.Random(lane*77+int(time.time())%1000); D='/mnt/project-files/pokemon/charmander/new/'
def log(*a): print('%.0fm'%((time.time()-t0)/60),*a,flush=True)
def sh(c,t): return subprocess.run('timeout %d %s'%(t,c),shell=True,capture_output=True,text=True).stdout
def groups():
    G=[]
    for f in glob.glob('*_6.pool'):
        t=f[:-7]
        if os.path.exists('/srv/bz/w/%s_6.State'%t) and re.match(r'(G\d|S\d|K\d)',t):
            v=max(r[0] for r in pickle.load(open(f,'rb')))
            if v>6665 and v<6900 and os.path.exists('honest_'+t): G.append((v,t))
    return sorted(G,reverse=True)
seen=set()
def photo(nm,grp=''):
    x=pickle.load(open(nm+'.p','rb')); best=0; W=x[5]; key=(grp,)+tuple(W[0][:4])
    if key in seen or (grp=='G10a' and W[0][1:4]==(6367,.115,-.358)): log('    already photographed',nm); return
    seen.add(key); T,y,p=W[0][1:4]; p=p+.006; sc='2'
    for k in range(3):
        sd=rng.randrange(1000,9999); o=sh('env SC=%s python3 sh4.py %s %.4f %.4f %d 58 %d 10,12,14'%(sc,nm,y,p,T+1,sd),130); m=re.search(r'shots\n(\d+)',o); s=int(m.group(1)) if m else 0
        log('    REAL PHOTO',nm,s,(o.split('shots\n')+[''])[1].split('\n')[0][:170]); f='sw_%s_%d.p'%(nm,sd)
        if s>=6590: shutil.copy(f,D); shutil.copy(nm+'.p',D); shutil.copy('/srv/bz/w/%s.State'%nm,D)
        if s>best and os.path.exists(f): r=pickle.load(open(f,'rb'))[0]; y,p=r[2][0],r[2][1]
        best=max(best,s); sc='.8'
        if s<6540: break
while time.time()-t0<mins*60:
    it+=1; Gs=groups()
    if (len(Gs)<4 or it%4==0) and lane<0:
        K='K%d%d%d'%(lane,it,rng.randrange(100)); o=sh('python3 run7.py H 5 %d %s'%(rng.randrange(6),K),250); 
        if os.path.exists(K+'_6.p'):
            x=pickle.load(open(K+'_6.p','rb')); pickle.dump((x[4],0,0),open(K+'_6.st','wb')); pickle.dump([(x[3],x[2])],open(K+'_6.pool0','wb')); sh('python3 rr.py %s_6.st %d %s_6.pool .5 %s_6.pool0'%(K,it,K,K),85); open('honest_'+K,'w').close(); log('new group',K,round(x[3]))
        continue
    v,t=Gs[min(len(Gs)-1,int(rng.expovariate(.35)))]; out='N%d%d'%(lane+3,it); o=sh('python3 lot9.py %s 6 %s 170 %d %d %s'%(t,out,rng.randrange(99999),rng.choice([0,0,99]),need),330); log('group',t,round(v),[l.strip()[:150] for l in o.split('\n') if 'in the game' in l][:9],o.strip().split('\n')[-1][:140])
    for f in sorted(glob.glob(out+'_7_*.p'),key=lambda f:-int(f.split('_')[-1][:-2]))[:2]:
        if int(f.split('_')[-1][:-2])>=6610: photo(f[:-2],t)
