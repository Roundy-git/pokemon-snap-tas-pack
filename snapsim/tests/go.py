import subprocess,sys,os,zipfile,shutil
P='/mnt/project-files/'; J=[('beach',P+'butterfree/Butterfree5010.bk2'),('volcano',P+'charmander/Charmander6710.bk2'),('river',P+'cloyster/Cloyster5310.bk2'),('cave',P+'grimer/Grimer4370.bk2'),
('tunnel',P+'magnemite/Magnemite5100.bk2'),('valley',P+'staryu/Staryu4620.bk2'),('river2',P+'bulbasaur/Bulbasaur6010.bk2'),('cave2',P+'muk/Muk4500.bk2'),('volcano2',P+'rapidash/Rapidash5840.bk2'),('river3',P+'poliwag/Poliwag5930.bk2'),('cave3',P+'zubat/Zubat5120.bk2'),('beach2',P+'bizhawk/NewSnorlax4060.bk2')]
from concurrent.futures import ThreadPoolExecutor
import time
def run(a):
    i,(n,f)=a; time.sleep(i*2 if i<4 else 0); d='/srv/bz/w/rec_'+n; os.makedirs(d,exist_ok=True); shutil.copy('/srv/sim/rec/rec.lua',d+'/r.lua'); shutil.copy(f,d+'/m.bk2')
    app='/srv/bz/fast'
    subprocess.run('chown -R ubuntu '+d,shell=True); t=time.time()
    subprocess.run(['su','ubuntu','-c','BZAPP=%s OUT=%s/o /srv/bz/go.sh %s/r.lua 900 %s/m.bk2'%(app,d,d,d)],stderr=subprocess.DEVNULL)
    print(n,round(time.time()-t),open(d+'/o.done').read() if os.path.exists(d+'/o.done') else 'FAIL',flush=True)
sel=sys.argv[1:]
with ThreadPoolExecutor(4) as p: list(p.map(run,enumerate([j for j in J if not sel or j[0] in sel])))
