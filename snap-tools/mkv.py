import subprocess
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def cap(L,size=20,y=492):
    s='pad=640:540:0:0:black'
    for a,b,t in L:
        for i,l in enumerate(t.split('|')): s+=f",drawtext=fontfile={F}:text='{l}':fontsize={size}:fontcolor=white:x=(w-tw)/2:y={y+i*22}:enable='between(n,{a},{b-1})'"
    return s
def ff(*a): subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
E=['-r','30','-c:v','libx264','-crf','17','-pix_fmt','yuv420p']
ff('-i','v_a.mp4','-vf',cap([(0,52,'1. Pester Ball the ledge Meowth'),(52,128,'Keep looking forward, about 2.5 s after the throw'),(128,999,'2. Look back to slow the cart')]),*E,'c1.mp4')
bc=[(0,25,'2. Look back to slow the cart'),(25,56,'3. Turn round, throw the apple at the pink flowers'),(56,77,'4. Look back for a moment'),(77,111,'5. Turn and line up where Meowth will stop'),(111,119,'Meowth stops'),(119,130,'6. Flute'),(130,999,'7. Zoom, then shoot the low crouch')]
ff('-i','v_b.mp4','-vf',cap(bc),*E,'c2.mp4')
ff('-i','v_b.mp4','-vf',"select='gte(n,100)',setpts=N/30/TB,"+cap([(0,11,'Slow motion (1/4 speed)|Meowth reaches the edge'),(11,19,'Slow motion (1/4 speed)|Meowth stops'),(19,30,'Slow motion (1/4 speed)|Flute, about 0.25 s after it stops'),(30,999,'Slow motion (1/4 speed)|Shot, about 0.6 s after the dance starts')])+',setpts=4*PTS',*E,'c3.mp4')
ff('-i','v_44.mp4','-vf',"select='gte(n,90)',setpts=N/30/TB,"+cap([(0,9999,'That photo in the report|(1000 + 1200) x 2 + 90 = 4490')])+',tpad=stop_mode=clone:stop_duration=2',*E,'c4.mp4')
ff('-i','v_45.mp4','-vf',cap([(0,170,'Simulated photo loaded into the report, not taken in a run|The 4490 shown is the old saved score'),(170,9999,'Simulated photo, Same PKMN is now 120|(1000 + 1200) x 2 + 120 = 4520')],17)+',tpad=stop_mode=clone:stop_duration=3',*E,'/mnt/project-files/pokemon/meowth/meowth_4520_simulated.mp4')
open('l.txt','w').write(''.join(f"file 'c{i}.mp4'\n" for i in(1,2,3,4)))
ff('-f','concat','-i','l.txt','-c','copy','-movflags','+faststart','/mnt/project-files/pokemon/meowth/meowth_4490_real_run.mp4')
