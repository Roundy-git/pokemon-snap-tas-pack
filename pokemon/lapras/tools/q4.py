import json,subprocess,sys,re
N=14
s=[[60,4,128],[140,4,128],[200,4,0xB0<<24],[230,4,128],[310,4,128]]; f=700
for i in range(N):
    s+=[[f,3,16],[f+40,4,0xB0<<24],[f+60,4,0xB0<<24],[f+90,4,128]]; f+=420
a=dict(tag='q2'+sys.argv[1],load='lab.st',sched=s,i0=int(sys.argv[1]),end=f+10)
o=subprocess.run(['xvfb-run','-a','python3','men.py',json.dumps(a)],capture_output=True,text=True,timeout=300).stdout
print(re.findall(r'\(\d+, 194, (\d+)\)',o))
