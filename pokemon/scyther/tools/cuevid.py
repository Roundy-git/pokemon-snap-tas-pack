import subprocess,os
FN=subprocess.getoutput("fc-list | grep -i 'bold' | cut -d: -f1 | head -1"); S='/srv/bz/w/scyh.mkv'; o=[]
def run(name,ss,dur,txt,freeze=False,slow=1):
    if name not in ('c3','ca'): o.append(name); return
    open(name+'.txt','w').write(txt); dt=f"drawtext=fontfile={FN}:textfile={name}.txt:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.75:boxborderw=8:x=14:y=70" if txt else 'null'
    if freeze: i=['-ss',str(ss),'-i',S,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo']; vf=f"[0:v]trim=end_frame=1,tpad=stop_mode=clone:stop_duration={dur},fps=60,{dt}[v];[1:a]atrim=0:{dur}[a]"
    else: i=['-ss',str(ss),'-t',str(dur),'-i',S]; vf=f"[0:v]setpts={slow}*PTS,fps=60,{dt}[v];[0:a]aresample=48000,aformat=channel_layouts=stereo"+(f",atempo={1/slow}" if slow!=1 else "")+"[a]"
    subprocess.run(['ffmpeg','-y','-v','error',*i,'-filter_complex',vf,'-map','[v]','-map','[a]','-t',str(dur*(1 if freeze else slow)),'-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-c:a','aac',name+'.mp4'],check=True); o.append(name)
f=lambda n:n/60
run('c0',76.2,f(4748)-76.2,'Never press R. Hands off until here.')
run('c1',f(4748),2.2,'1. C-left as the track bends left',True)
run('c2',f(4748),f(4831-4748),'Aim right, into the grass near its far edge')
run('c3',f(4830),2.6,'2. Pester ball here',True)
run('c4',f(4831),f(5043-4831),'Scyther jumps out. Get the crosshair ready:\nchest height, just LEFT of its chest')
run('c5',f(5043),3.5,'3. Just after it starts its slash (~0.3 s):\nB, then hold Z. Do not touch the stick again',True)
run('c6',f(5043),f(5069-5043),'')
run('c7',f(5069),3,'4. A, 0.43 s after B, as the ball bursts\nand Scyther is lowest',True)
run('c8',f(5069),1.2,'')
run('c9',f(4990),f(5075-4990),'Again at half speed: B, Z ... A',slow=2)
run('ca',f(6760),4.5,'')
open('l.txt','w').write(''.join(f"file '{n}.mp4'\n" for n in o)); subprocess.run('ffmpeg -y -v error -f concat -safe 0 -i l.txt -c copy -movflags +faststart /mnt/project-files/pokemon/scyther/Scyther_low_input_cues.mp4',shell=True,check=True)
