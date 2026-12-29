import subprocess
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24)
L=[(0,'Hold R, aim up at the ledge Meowth'),(29,'Pester ball'),(36,'Keep holding R'),(95,'Let go of R'),(163,'Flick 1: C-right, C-left'),(187,'Flick 2: C-right, C-left'),(219,'Apple'),(235,'Flick 3: C-right, C-left'),(262,'Stick turn to Meowth'),(292,'Flute, then zoom'),(312,'Photo')]
out='/mnt/project-files/pokemon/meowth/run4520/meowth_4520_full_run.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','640x540','-r','30','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
for i in range(328):
    im=Image.new('RGB',(640,540),(15,15,20)); im.paste(Image.open(f'fs/{i:03d}.png').convert('RGB'),(0,60)); d=ImageDraw.Draw(im)
    t=[x for k,x in L if k<=i][-1]; d.text((16,16),t,font=F,fill='white'); rep=1
    if i==314: rep=75; d.text((130,16),'4520 = (1000 + 1200) x 2 + 120',font=F,fill=(255,220,90))
    for _ in range(rep): p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
