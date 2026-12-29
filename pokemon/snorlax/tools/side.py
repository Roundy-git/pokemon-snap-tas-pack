import pickle,subprocess
from PIL import Image,ImageDraw,ImageFont
F=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
L=pickle.load(open('/tmp/w/fr_j11.p','rb')); R=pickle.load(open('/tmp/w/fr_n5.p','rb'))
sL=[i for i,f in enumerate(L) if f[5]==14][0]; sR=[i for i,f in enumerate(R) if f[5]==14][0]; print(sL,sR,len(L),len(R),L[0][1:3])
img=lambda f: Image.frombytes('RGB',(f[1],f[2]),f[0]).transpose(1).resize((640,480)).crop((60,43,580,443))
def comb(k,cap):
    im=Image.new('RGB',(1064,500),(18,20,28)); d=ImageDraw.Draw(im)
    for X,T,Q,s in((8,'Your 4060 spot',L,sL),(536,'New spot',R,sR)):
        f=Q[max(0,min(len(Q)-1,s+k))]; im.paste(img(f),(X,44)); d.text((X+4,10),T,font=F(20),fill='white')
        x=X+4
        for n,on in(('Flute',f[6]&0x400),('Zoom (Z)',f[6]&0x20),('Photo (A)',f[6]&0x80 or cap)):
            w=int(d.textlength(n,font=F(16)))+16; d.rounded_rectangle((x,456,x+w,484),6,fill=(60,150,90) if on else (40,44,56)); d.text((x+8,461),n,font=F(16),fill='white' if on else (130,135,150)); x+=w+8
        if cap: d.text((x+6,460),'4060',font=F(18),fill=(255,210,60))
    return im
p='/mnt/project-files/pokemon/snorlax/'
im=comb(0,True); im.save(p+'snorlax-two-spots.png')
o=p+'snorlax-two-spots.mp4'; ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1064x500','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',o],stdin=subprocess.PIPE)
seq=[(k,False) for k in range(-130,0)]+[(0,True)]*75
for k in range(-40,0): seq+=[(k,False)]*4
seq+=[(0,True)]*90
c={}
for q in seq:
    if q not in c: c[q]=comb(*q).tobytes()
    ff.stdin.write(c[q])
ff.stdin.close(); ff.wait()
