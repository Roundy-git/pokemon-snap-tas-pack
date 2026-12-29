import json,subprocess
s=[[60,4,128],[140,4,128],[200,4,0xB0<<24],[230,4,128],[310,4,128],[700,3,16],[740,4,0xB0<<24],[770,4,128],[850,4,128]]
a=dict(tag='q1',gfx=1,load='lab.st',sched=s,end=1180,shots=[222,480,560,690,725,755,765,785,800,840,870,900,950,1000,1050,1100,1150,1175])
o=subprocess.run(['xvfb-run','-a','python3','men.py',json.dumps(a)],capture_output=True,text=True,timeout=300).stdout
print([l for l in o.split('\n') if l.startswith('(')][:3])
