# bat.py tag idx [ddn] : make the start state a plan wants, ride it, photo
import sys,pickle,subprocess,os
tag,idx=sys.argv[1],int(sys.argv[2]); s,(p,r),m,dd,v=pickle.load(open('/tmp/sh/s/RP2_%s.p'%tag,'rb'))[idx]; bo,an,de,dn=dd; n=r['L'][0]+r['rows'][m][0]
m2=de*3//2; T=bo+962
while T-n-1058-de<0: T+=240
pre=T-n-1058-de; m1=round(pre*1.5/3)*3; st='%s%d'%(tag.upper(),idx); os.chdir('/tmp/cl')
o=subprocess.run(['timeout','55','python3','k2.py',str(m1),str(m2),st],capture_output=True,text=True).stdout.strip()
for d in ([dn] if len(sys.argv)<4 else eval(sys.argv[3])):
    e=dict(os.environ,DN1=str(d),SUF='d%d'%d); x=subprocess.run(['timeout','55','python3','live.py',st,tag,'%d:%s:1:0'%(idx,st)],capture_output=True,text=True,env=e).stdout
    print(st,'m',m1,m2,o.split('from')[0],'dn',d,'|',x[:330].replace('np.float64',''),'...',x[x.find('photo view'):x.find('maxerr')],flush=True)
