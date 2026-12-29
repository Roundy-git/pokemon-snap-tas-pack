import subprocess,sys,pickle,time,os
sys.path.insert(0,'/tmp/r')
# autob.py TAG I SRC [mins]: alternate search and real throw from the real state SRC until no throw helps
tag,i,src,mins=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4])
os.chdir('/tmp/r'); LOGF=open('auto_%s.log'%tag,'a'); say=lambda *a:print(time.strftime('%H:%M:%S'),tag,*a,file=LOGF,flush=True)
if src!=tag:
    for e in('.p','.pool'): 
        if os.path.exists('%s_%d%s'%(src,i,e)): os.system('cp %s_%d%s %s_%d%s'%(src,i,e,tag,i,e))
    os.system('cp /srv/bz/w/%s_%d.State /srv/bz/w/%s_%d.State'%(src,i,tag,i))
import rr
def quick(f):
    x=pickle.load(open(f,'rb')); s=rr.np.frombuffer(x[4],rr.cr.SM).copy(); lo=x[1]+46
    R=rr.multi(s,[x[2]],12,8,60,int(time.time())%9999,lo); say('   ',f,'after throw %.0f, quick search'%x[3],[round(r[0]) for r in R]); pickle.dump([(r[0],r[1]) for r in R if r[0]],open(f[:-2]+'.pool','wb')); return R[0][0]
for n in range(12):
    t='%s_%d'%(tag,i); inp,lt,plan,w,sb=pickle.load(open(t+'.p','rb')); pickle.dump((sb,0,0),open(t+'.st','wb')); pickle.dump([(w,plan)],open(t+'.sd','wb')); ex=[]
    if os.path.exists(t+'.pool'): os.replace(t+'.pool',t+'.pool0'); ex=[t+'.pool0']
    seed=str(int(time.time())%10000); subprocess.run(['python3','rn.py',t+'.st',seed,t+'.pool',str(mins),t+'.sd']+ex,env=dict(os.environ,LO=str(lt+46)),stdout=open(t+'.log','w'),stderr=subprocess.STDOUT)
    L=open(t+'.log').read().strip().split('\n')[-1]; say(i,'state worth %.0f'%w,'after search',L[-110:])
    P=pickle.load(open(t+'.pool','rb'))
    if not P: say('nothing'); break
    if 0: say('DONE, no further throw helps: %.0f'%P[0][0]); break
    ps=[subprocess.Popen(['timeout','-k','3','150','python3','run7.py',tag,str(i),str(-1-n),'%s%d'%(tag,n)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True) for n in range(2)]; best=(-1,)
    for n,p in enumerate(ps):
        o=p.communicate()[0].replace('np.float64',''); say('option',n,o.strip()[-900:])
        f='%s%d_%d.p'%(tag,n,i+1)
        if 'real state' in o:
            w=quick(f)
            if w>best[0]: best=(w,n)
    if best[0]<0: break
    os.system('cp %s%d_%d.p %s_%d.p; cp /srv/bz/w/%s%d_%d.State /srv/bz/w/%s_%d.State'%(tag,best[1],i+1,tag,i+1,tag,best[1],i+1,tag,i+1)); os.system('cp %s%d_%d.pool %s_%d.pool'%(tag,best[1],i+1,tag,i+1)); say('CHOSE',best)
    i+=1
