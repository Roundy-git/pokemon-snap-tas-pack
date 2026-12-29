# drv.py start pooldir rounds secs : repeated ra.py runs from the best plans found so far
import subprocess,glob,pickle,random,sys,os,shutil,time
s,P,n,secs=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; k=int(time.time())%100000
def top():
    O=sorted(((pickle.load(open(f,'rb'))[0],f) for f in glob.glob(P+'/*.p')),reverse=True); return O
for r in range(n):
    O=top(); J=[]
    for c in range(4):
        i=0 if c==0 else random.randrange(min(len(O),2+2*c)); T=(40,100,180,300)[c] if r%2==0 else (25,60,120,200)[c]; k+=1; J.append((k,subprocess.Popen(['python3','ra.py',s,'d',secs,O[i][1],str(k),str(T)],stdout=subprocess.PIPE,text=True)))
    for k_,p in J:
        o=p.communicate()[0]; 
        if os.path.exists('ra_d_%d.p'%k_): shutil.move('ra_d_%d.p'%k_,P+'/%d.p'%k_)
        print(r,o.strip()[:330],flush=True)
    print('== best',top()[0],flush=True)
