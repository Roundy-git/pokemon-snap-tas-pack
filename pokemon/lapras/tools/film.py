import subprocess,os,sys
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
SRC='/srv/bz/w/full.mkv'; D='/tmp/w/seg'; os.makedirs(D,exist_ok=True); GOLD=(255,210,60)
# (frame0, frame1, title, body)
S=[(0,600,'Start from a reset','Reset the console first.\n\nGo to River. It must be the first course you enter.'),
(600,1110,'River 1: Retry','Press Start as soon as you get control. You have 1.3 seconds.\n\nPick Retry.'),
(1110,1610,'River 2: Quit','Same again, but pick Quit.'),
(1610,2270,'Tunnel 1: Retry','Pause any time in the first 20 seconds.\n\nDon\'t throw anything or press R.'),
(2270,2940,'Tunnel 2: Retry','Again, no rush.'),
(2940,3530,'Tunnel 3: Retry','One more after this.'),
(3530,4870,'Tunnel 4: Quit','That was 2 River starts and 4 Tunnel starts.\n\nThe Lapras rolls are now set.'),
(4870,6000,'Beach','No R, no C buttons, no items. Don\'t touch the stick yet.'),
(6000,6500,'Photo 1','Hold Z while facing forward, then aim just right of the far palm tree.\n\nShoot on the red dot. You have about 4 seconds.\n\nKeep holding Z until the end.'),
(6500,9400,'Keep holding Z','The cart keeps the same speed wherever you aim while Z is held.'),
(9400,9900,'Photo 2','The Lapras out in the open water. Shoot on the red dot.\n\nYou have about 5 seconds.'),
(9900,12350,'Keep holding Z','Turn to the right for the last one.'),
(12350,12710,'Photo 3','All three come up together.\n\nShoot when the big one has turned and the red dot is on it. About 0.6 seconds, aim barely matters.'),
(12710,15850,'Result: 3530','A random aim gives about 3430 on average.')]
def panel(t,b,fn):
    im=Image.new('RGB',(1280,720),(18,20,28)); d=ImageDraw.Draw(im); y=60
    def w(s,f,c,h):
        nonlocal y
        for p in s.split('\n'):
            l=''
            for x in p.split():
                if d.textlength((l+' '+x).strip(),font=f)>280: d.text((980,y),l,font=f,fill=c); y+=h; l=x
                else: l=(l+' '+x).strip()
            d.text((980,y),l,font=f,fill=c); y+=h
    w(t,F(28),GOLD,36); y+=14; w(b,F(20,False),(225,230,238),28); assert y<700,(t,y); im.save(fn)
def seg(i):
    a,b,t,x=S[i]; panel(t,x,'%s/p%d.png'%(D,i))
    subprocess.run(['ffmpeg','-v','error','-y','-ss','%.4f'%(a/60),'-i',SRC,'-loop','1','-framerate','60','-i','%s/p%d.png'%(D,i),'-filter_complex','[0:v]scale=960:720:flags=neighbor[g];[1:v][g]overlay=0:0:shortest=1,format=yuv420p','-frames:v',str(b-a),'-an','-r','60','-c:v','libx264','-preset','veryfast','-crf','20','%s/s%02d.mp4'%(D,i)],check=True)
if __name__=='__main__':
    if sys.argv[1]=='pv':
        for i,s in enumerate(S): panel(s[2],s[3],'%s/p%d.png'%(D,i))
    elif sys.argv[1]=='join':
        open(D+'/l.txt','w').write(''.join("file 's%02d.mp4'\n"%i for i in range(len(S))))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',D+'/l.txt','-i',SRC,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','128k','-t','%.3f'%(S[-1][1]/60),'-movflags','+faststart','/mnt/project-files/pokemon/lapras/lapras_3530_bizhawk.mp4'],check=True)
    else:
        for i in map(int,sys.argv[1].split(',')): seg(i)
