from g3 import *
B=dict(K4,resume='kk',end=645,save=550,pr=100); js=[]
n=0
for (x,z) in((-480,3880),(-450,3920),(-420,3880),(-520,3880)):
    for rt,mE in(([[413,436]],50),([[413,434]],35)):
        js.append(dict(B,tag=f'X{n}',mar=dict(K4['mar'],E=mE),rights=rt,lures=[[380,470,x,z]])); n+=1
go(js)
for j in js: shutil.copy(f"run_{j['tag']}/state/{j['tag']}.st",f"/tmp/w/{j['tag']}.st")
