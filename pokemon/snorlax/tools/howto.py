import pickle,io,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
P1={f:(j,v) for f,j,v in pickle.load(open('/tmp/w/p1.p','rb'))}; W=pickle.load(open('/tmp/w/fr_W2.p','rb')); V=pickle.load(open('/tmp/w/fr_V2.p','rb'))
raw=lambda f: Image.frombytes('RGB',(f[1],f[2]),f[0]).transpose(1)
fi=[i for i,f in enumerate(W) if f[6]&0x400][0]; sh=[i for i,f in enumerate(W) if f[5]==14][0]
GX,GY,GW,GH=20,30,880,660; BG=(18,20,28); GOLD=(255,210,60)
def wrap(d,t,f,w):
    o=[]
    for para in t.split('\n'):
        l=''
        for x in para.split():
            if d.textlength((l+' '+x).strip(),font=f)>w: o.append(l); l=x
            else: l=(l+' '+x).strip()
        o.append(l)
    return o
bases={}
def base(step,title,body):
    k=(step,title,body)
    if k not in bases:
        im=Image.new('RGB',(1280,720),BG); d=ImageDraw.Draw(im)
        if step: d.ellipse((924,34,980,90),fill=GOLD); d.text((952,62),str(step),font=F(32),fill=BG,anchor='mm')
        y=104
        for l in wrap(d,title,F(30),340): d.text((924,y),l,font=F(30),fill='white'); y+=38
        y+=12
        for l in wrap(d,body,F(23,False),340): d.text((924,y),l,font=F(23,False),fill=(215,220,230)); y+=32
        bases[k]=im
    return bases[k]
def frame(img,v,txt,deco=None):
    im=base(*txt).copy(); im.paste(img.resize((GW,GH)),(GX,GY)); d=ImageDraw.Draw(im); x=924; y=620
    for n,m in(('Flute',0x400),('C-right',0x100),('Z',0x20),('A',0x80)):
        w=int(d.textlength(n,font=F(18)))+20; on=v&m; d.rounded_rectangle((x,y,x+w,y+36),8,fill=(60,150,90) if on else (40,44,56)); d.text((x+10,y+7),n,font=F(18),fill='white' if on else (130,135,150)); x+=w+8
    if deco: deco(d)
    return im
S=GW/640; pt=lambda x,y:(GX+x*S,GY+y*S)
def label(d,x,y,t,c=GOLD):
    f=F(22); w=d.textlength(t,font=f); px,py=pt(x,y); d.rounded_rectangle((px-8,py-6,px+w+8,py+32),6,fill=(0,0,0)); d.text((px,py),t,font=f,fill=c)
def ring(d,x,y,r=30): a,b=pt(x,y); d.ellipse((a-r,b-r,a+r,b+r),outline=GOLD,width=5)
def card(lines):
    im=Image.new('RGB',(1280,720),BG); d=ImageDraw.Draw(im); y=170
    for t,s,c in lines:
        for l in wrap(d,t,F(s,s>30),1080): d.text((640,y),l,font=F(s,s>30),fill=c,anchor='ma'); y+=int(s*1.45)
        y+=22
    return im
T={1:(1,'Pick the third song','After you pass Doduo, press the flute (C-down) 3 times, about 2 seconds apart.\n\nThen leave it alone. It stops by itself.'),
2:(2,'Look sideways','When you see Meowth on the ledge ahead, press C-right once.\n\nThen leave the stick alone.'),
3:(3,'Flute, once','Press it when the edge of the cliff reaches your crosshair.'),
4:(4,'Turn right and zoom','Turn right to Snorlax, then hold Z. Keep holding it.'),
5:(5,'Line it up','Crosshair on the left edge of the belly, where it meets the grass.\n\nIf unsure, aim a little high. Aiming low cuts off the ears and ruins the 4060.\n\nThe cart keeps moving, so keep correcting.'),
6:(6,'Tap A quickly','Start tapping when both arms go up. Keep tapping until Snorlax leans over.'),
7:(6,'This is the photo','The hand has just dropped to about crosshair height.')}
def p1f(k): j,v=P1[k]; return Image.open(io.BytesIO(j)),v
def clip():
    yield card([('Snorlax 4060',60,GOLD),('An easy setup for new players',36,'white'),('Shown in an emulator, with normal controller inputs',26,(190,195,205))]),90
    for k in range(975,1225): i,v=p1f(k); yield frame(i,v,T[1]),1
    for k in range(1885,1960): i,v=p1f(k); yield frame(i,v,T[2]),1
    for k in range(5,fi-14): yield frame(raw(W[k]),W[k][6],T[2] if k<25 else T[3]),1
    for k in range(fi-14,fi): yield frame(raw(W[k]),0,T[3]),4
    yield frame(raw(W[fi]),0x400,T[3],lambda d:(ring(d,320,244),label(d,330,285,'Edge at crosshair: flute!'))),110
    for k in range(fi,fi+70): yield frame(raw(W[k]),W[k][6],T[4]),1
    for k in range(fi+70,sh-20): yield frame(raw(W[k]),W[k][6],T[5]),2
    yield frame(raw(W[sh-20]),0x20,T[5],lambda d:(ring(d,320,244,42),label(d,75,300,'Left edge of the belly'))),170
    for k in range(sh-20,sh): yield frame(raw(W[k]),W[k][6],T[6]),5
    yield frame(raw(V[sh]),0xa0,T[7],lambda d:(ring(d,307,200,36),label(d,75,60,'4060'),label(d,75,150,'Hand is down to here'),label(d,75,100,'Ear just inside the top'))),170
    st=Image.new('RGB',(1280,720),BG); d=ImageDraw.Draw(st); d.text((640,50),'The timing',font=F(40),fill=GOLD,anchor='ma')
    for i,(k,a,b,c) in enumerate(((sh-6,'0.2 s early','3900','white'),(sh,'Just right','4060',GOLD),(sh+6,'0.2 s late','4000','white'))):
        st.paste(raw(V[k]).crop((60,43,580,443)).resize((406,312)),(16+421*i,150)); d.text((219+421*i,480),a,font=F(28),fill=c,anchor='ma'); d.text((219+421*i,522),b,font=F(40),fill=c,anchor='ma')
    d.text((640,620),'You can only take one photo every 0.2 seconds, so where your taps land is part luck.',font=F(24,False),fill=(215,220,230),anchor='ma')
    yield st,200
    R=('','Full speed','The whole thing, with no pauses.')
    for k in range(1885,1960): i,v=p1f(k); yield frame(i,v,R),1
    for k in range(5,sh+1): yield frame(raw(W[k]),W[k][6],R),1
    yield frame(raw(V[sh]),0xa0,R,lambda d:label(d,75,60,'4060')),60
    yield card([('It takes retries',50,GOLD),(sys.argv[1],30,'white'),('Missed? Restart and go again. On the right frame, most misses still score 4020 or 4040.',30,'white')]),180
if __name__=='__main__':
    o='/mnt/project-files/pokemon/snorlax/snorlax-4060-how-to.mp4'
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',o],stdin=subprocess.PIPE)
    t=0; marks=[]
    for im,n in clip():
        b=im.tobytes(); 
        if n>50: marks.append(round((t+n/2)/30,1)); im.save(f'/tmp/w/hw_{len(marks)}.png')
        for _ in range(n): ff.stdin.write(b)
        t+=n
    ff.stdin.close(); ff.wait(); print(t/30,marks)
