import json,subprocess,sys,re
c=int(sys.argv[1]); N=int(sys.argv[2]); d=int(sys.argv[3])  # course idx, retries, pause delay after HUD
s=[[60,4,128],[140,4,128]]; f=200
for i in range(c): s.append([f,4,0xB0<<24]); f+=30
s+=[[f,4,128],[f+80,4,128]]; f+=80
G0=241+d
f+=G0
for i in range(N):
    s+=[[f,3,16],[f+40,4,0xB0<<24],[f+60,4,0xB0<<24],[f+90,4,128]]; f+=int(sys.argv[4])
a=dict(tag='q5%d_%d'%(c,d),load='lab.st',sched=s,end=f+10,gfx=len(sys.argv)>5,shots=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [])
o=subprocess.run(['xvfb-run','-a','python3','men.py',json.dumps(a)],capture_output=True,text=True,timeout=300).stdout
print(re.findall(r'\((\d+, \d+, \d+)\)',o) if N<2 else re.sub(r'exec.*','',o[-3000:]))
