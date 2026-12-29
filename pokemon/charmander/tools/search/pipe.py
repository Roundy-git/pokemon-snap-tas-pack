import subprocess,pickle,os,sys,time,glob,re,shutil
# pipe.py LANE MINS : sixth apple for real (run7) -> best two states -> refine plan -> precise last throw (lot6) -> photo sweep (sh3, no pause)
lane,mins=sys.argv[1],float(sys.argv[2]); t0=time.time(); it=0
def log(*a): print('%.0fm'%((time.time()-t0)/60),*a,flush=True)
def sh(c,t): 
    try: return subprocess.run('timeout %d %s'%(t,c),shell=True,capture_output=True,text=True).stdout
    except Exception as e: return str(e)
def photo(nm):
    code="from rr import *\nq=np.frombuffer(pickle.load(open('%s.p','rb'))[4],cr.SM).copy(); L=[]\nfor i in range(120):\n    cr.run(q,1); w,o=pano(eyeS(q),mons(q[0])) if q[0]['T']>6335 else (0,0)\n    if w: L.append((w,int(q[0]['T']),float(o[1]),float(o[2])))\nL.sort(reverse=True); print(*L[0]); print([(l[1],round(l[0])) for l in L[:4]])"%nm
    out=sh('python3 -c "%s"'%code.replace('"','\\"'),50).split('\n')
    if len(out)<2: return log('no pano',nm)
    w,T,y,p=map(float,out[0].split()); log('  photo',nm,out[1]); best=0
    for k,(dy,dz) in enumerate(((-.05,24),(-.02,21))):
        o=sh('python3 sh3.py %s %.4f %.4f %d %d 62 %d'%(nm,y+dy,max(-.36,p+.012),T,dz,700+k+int(lane)*10),125); m=re.search(r'shots\n(\d+)',o); s=int(m.group(1)) if m else 0; f='sw_%s_%d.p'%(nm,700+k+int(lane)*10)
        log('    real photo',s,(o.split('shots\n')+[''])[1].split('\n')[0][:110]); best=max(best,s)
        if s>=6590: shutil.copy(f,'/mnt/project-files/pokemon/charmander/new/'); shutil.copy(nm+'.p','/mnt/project-files/pokemon/charmander/new/')
        if s and s<6450: break
while time.time()-t0<mins*60:
    k=(int(lane)*2+it)%6; G='G%s%d'%(lane,it); it+=1; o=sh('python3 run7.py H 5 %d %s'%(k,G),240); m=re.findall(r're-planned from real \[([^\]]*)',o); log(G,'plan',k,m and m[0][:60])
    for n in ('%s_6'%G,'%s_6_t0'%G):
        if not os.path.exists(n+'.p') or time.time()-t0>mins*60: continue
        x=pickle.load(open(n+'.p','rb')); 
        if n.endswith('t0') and x[3]<6640: continue
        tag=G+('a' if n.endswith('_6') else 'b'); pickle.dump(x,open(tag+'_6.p','wb')); pickle.dump((x[4],0,0),open(tag+'_6.st','wb')); shutil.copy('/srv/bz/w/%s.State'%n,'/srv/bz/w/%s_6.State'%tag); pickle.dump([(x[3],x[2])],open(tag+'_6.pool0','wb'))
        sh('python3 rr.py %s_6.st %d %s_6.pool .5 %s_6.pool0'%(tag,it,tag,tag),80)
        if not os.path.exists(tag+'_6.pool'): continue
        v=max(r[0] for r in pickle.load(open(tag+'_6.pool','rb'))); log('  state',tag,'best plan %.0f'%v)
        if v<6660: continue
        o=sh('python3 lot6.py %s 6 L%s 150 %d'%(tag,tag,it),260); l=[a for a in o.split('\n') if a.startswith('best')]; log('  last throws',l[-1][:90] if l else o[-150:])
        F=sorted(glob.glob('L%s_7_*.p'%tag),key=lambda f:-int(f.split('_')[-1][:-2]))
        for f in F[:2]:
            if int(f.split('_')[-1][:-2])>=6640: photo(f[:-2])
