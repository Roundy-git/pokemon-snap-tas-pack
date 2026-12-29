import sys,subprocess,zipfile,wave,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
S0=331; W,H=1280,720
F=lambda n,b=True: ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf'%('Bold' if b else 'Regular'),n)
f16,f18,f20,f23,f32,f44=F(16),F(18,0),F(20),F(23,0),F(31),F(44)
BG=(18,20,28); PAN=(28,31,42); WH=(240,240,245); GR=(150,155,170); YE=(255,205,60); GN=(110,225,130); RE=(255,95,85); BL=(80,140,255)
z=zipfile.ZipFile('/srv/bz/w/e31.bk2'); LOG=[l for l in z.read('Input Log.txt').decode().split('\n') if l.startswith('|')]
def inp(k):
    if S0+k<0 or S0+k>=len(LOG): return 0,0,''
    p=LOG[S0+k].split('|')[2].split(','); b=p[2]; return int(p[0]),int(p[1]),b
# buttons string order: U D L R S Z B A cU cD cL cR L R
def btn(k): x,y,b=inp(k); return dict(Z=b[5]!='.',A=b[7]!='.',CL=b[10]!='.',CR=b[11]!='.',R=b[13]!='.')
THR=[(7,'Apple 1'),(137,'Apple 2'),(230,'Apple 3'),(278,'Apple 4'),(316,'Photo')]
def wrap(d,t,f,w):
    out=[];c=''
    for q in t.split():
        if d.textlength((c+' '+q).strip(),font=f)>w: out.append(c); c=q
        else: c=(c+' '+q).strip()
    return out+[c]
def tl(k): return 40+(k+20)*1200/360
def frame(k,title,lines,mark=None,speed='',img=None,big=None,tags=()):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    g=img if img is not None else Image.open('/tmp/g/k/%04d.png'%(S0+k)).convert('RGB')
    im.paste(g.resize((800,600),Image.BILINEAR),(0,0)); d.rectangle((800,0,W,600),fill=PAN)
    if mark:
        x,y,lab,ins=mark; X,Y=x*1.25,y*1.25
        if ins:
            r=40; c=g.crop((x-r,y-r*3//4,x+r,y+r*3//4)).resize((296,222),0); im.paste(c,(12,12)); d.rectangle((10,10,309,235),outline=YE,width=3); d.line((309,235,X-22,Y-22),fill=YE,width=2)
        d.ellipse((X-28,Y-28,X+28,Y+28),outline=YE,width=4)
        if lab:
            w=d.textlength(lab,font=f20); lx=min(max(8,X-w/2),792-w); ly=Y+36; d.rectangle((lx-6,ly-3,lx+w+6,ly+25),fill=(0,0,0)); d.text((lx,ly),lab,font=f20,fill=YE)
    for x,y,lab in tags:
        w=d.textlength(lab,font=f20); d.rectangle((x*1.25-w/2-7,y*1.25,x*1.25+w/2+7,y*1.25+30),fill=(0,0,0)); d.text((x*1.25-w/2,y*1.25+3),lab,font=f20,fill=GN)
    if speed: w=d.textlength(speed,font=f20); d.rectangle((786-w-10,556,792,588),fill=(0,0,0)); d.text((788-w-4,560),speed,font=f20,fill=WH)
    if big: w=d.textlength(big,font=f44); d.rectangle((400-w/2-16,520,400+w/2+16,582),fill=(0,0,0)); d.text((400-w/2,527),big,font=f44,fill=YE)
    y=22
    for l in wrap(d,title,f32,440): d.text((820,y),l,font=f32,fill=YE); y+=38
    y+=8
    for t in lines:
        col=WH
        if t[0] in '+-*': col={'+':GN,'-':RE,'*':YE}[t[0]]; t=t[1:]
        for l in wrap(d,t,f23,440): d.text((820,y),l,font=f23,fill=col); y+=29
        y+=9
    if y>402: print('TEXT TOO LONG',title,y,file=sys.stderr)
    # controller
    if k is not None:
        x,yy,_=inp(k); b=btn(k); cx,cy=890,505; d.text((820,412),'STICK',font=f16,fill=GR); d.ellipse((cx-62,cy-62,cx+62,cy+62),outline=GR,width=3); d.line((cx-62,cy,cx+62,cy),fill=(60,64,80)); d.line((cx,cy-62,cx,cy+62),fill=(60,64,80))
        px,py=cx+x*.62,cy-yy*.62; d.line((cx,cy,px,py),fill=WH,width=5); d.ellipse((px-13,py-13,px+13,py+13),fill=YE if x or yy else GR)
        for n,lab,bx,by,r,c in (('CL','C<',1010,470,24,YE),('CR','C>',1072,470,24,YE),('A','A',1190,470,32,BL),('Z','Z',1040,550,26,(200,200,210)),('R','R',1150,550,26,(200,200,210))):
            on=b[n]; d.ellipse((bx-r,by-r,bx+r,by+r),fill=c if on else (45,49,64),outline=c,width=3); w=d.textlength(lab,font=f20); d.text((bx-w/2,by-12),lab,font=f20,fill=(0,0,0) if on else GR)
        # timeline
        d.line((tl(-20),660,tl(340),660),fill=GR,width=2)
        d.rectangle((tl(9),654,tl(135),666),fill=(80,85,105)); d.text((tl(60),670),'hold R',font=f16,fill=GR); d.rectangle((tl(296),654,tl(324),666),fill=(80,85,105)); d.text((tl(296)-2,634),'Z',font=f16,fill=GR)
        for kk,n in THR:
            c=GN if k>=kk else BL; d.ellipse((tl(kk)-8,652,tl(kk)+8,668),fill=c); w=d.textlength(n,font=f16); d.text((tl(kk)-w/2,612),n,font=f16,fill=WH)
        if -20<=k<=340: d.line((tl(k),632,tl(k),690),fill=YE,width=3)
        last=[q for q in THR if q[0]<=k]; t='frame %d'%k if k>=0 else ''
        if last and k<=330 and k>last[-1][0]: n=k-last[-1][0]; t+='     %d frames (%.2f s) after %s'%(n,n/60,last[-1][1].lower())
        d.text((40,692),t,font=f18,fill=WH)
        if k>=0: d.text((tl(340)-d.textlength('frame 0 = the A that skips the intro, 60 frames = 1 second',font=f16),694),'frame 0 = the A that skips the intro, 60 frames = 1 second',font=f16,fill=GR)
    return im
OV='The plan'; OL=['1. Apple 1 stops the LEFT one.','2. Apple 2 hits it, so it stays there.','3. Apple 3 stops the MIDDLE one and the RIGHT one.','4. Apple 4 stops the LEFT one again.','5. Photo from the front.']
A1=['Wait for the intro picture and hold the stick up. First A skips the intro, second A throws.','Let go of the stick just before the second A.','*Second A: 7 or 8 frames after the first.']
R1=['Right after the throw press C-Right and hold R.','*C-Left 45 frames after the throw to look forward again. Keep holding R.']
A2=['Let go of R and throw at once.','*130 frames (2.2 s) after apple 1.','Aim just above its head.','One frame late is still fine.']
LK=['Push the stick all the way left for about 40 frames, then come back.','The cart drifts to the side while you look away. That gives the photo its angle.']
A3=['*93 frames (1.55 s) after apple 2.','Aim at the edge of the hill, left of the apple on the ground.','Bounce 1 stops the middle one. Bounce 2 has to stop the right one.','-Too far right, too high or too late: the right one runs past.']
A3b=['Bounce 1: the middle one stops at frame 249.','Bounce 2: the right one has to stop at 295 to 297.','Move the cursor straight to the feet of the left one now.']
A4=['*48 frames (0.8 s) after apple 3.','Aim at the feet of the left one.','Throw BEFORE it runs. It starts at 297, the apple lands at 299.','If you are unsure, 1 or 2 frames late is better than early.']
A4b=['Frame 296: the right one stops.','Frame 299: the left one stops again.','-Right one still running at 298? The best you can get is about 5600.']
PH=['Press Z 18 frames after apple 4.','*Photo 36 to 40 frames after apple 4, best at 38.','Put the dot in the gap between the left one and the middle one.']
CL=['The dot must stay GREY and just left of the middle one. Then the big left one counts.','-The TAS is right on the edge. Almost the same picture gave 5310 once.','+Aim a little further left than the TAS.']
PR=['Full speed. You hear a click on every throw and on the photo.','Learn the rhythm:','*130 / 93 / 48 / 38 frames']
P=lambda k0,k1,m,t,l,sp='',**kw: ('p',k0,k1,m,t,l,sp,kw)
Q=lambda k,s,t,l,mark=None,**kw: ('h',k,s,t,l,mark,kw)
SEG=[P(-45,331,1,OV,OL,'full speed'),('oak',3.5,'5830 on Oak\'s screen',['Now every step in slow motion.']),
 P(-14,7,4,'1. Double tap A',A1,'1/4 speed'),Q(7,5,'1. Double tap A',A1,(317,234,'',False),big='A'),
 P(8,52,3,'Turn right, hold R',R1,'1/3 speed'),Q(52,3,'Turn right, hold R',R1),P(53,64,3,'Turn right, hold R',R1,'1/3 speed'),
 Q(64,4.5,'Check apple 1',['The left one must be standing up here.','-If not, restart.'],(145,265,'left one stopped',False)),
 P(65,137,2,'Hold R, aim at the left one',['Keep holding R for this whole part.','Bring the cursor just above its head.'],'1/2 speed'),
 Q(137,7,'2. Apple 2',A2,'m2',big='A'),P(138,169,4,'2. Apple 2',['It hits at frame 169.','The hit makes it shake, so it stays there until frame 297.'],'1/4 speed'),
 P(170,229,4,'Look left',LK,'1/4 speed'),Q(230,11,'3. Apple 3, the hard one',A3,'m3',big='A'),P(231,249,5,'3. Apple 3',A3b,'1/5 speed'),
 Q(249,4,'3. Apple 3',A3b,tags=((480,170,'LEFT'),(590,250,'MIDDLE'))),P(250,277,5,'3. Apple 3',A3b,'1/5 speed'),
 Q(278,9,'4. Apple 4',A4,'m4',big='A'),P(279,299,6,'4. Apple 4',A4b,'1/6 speed'),Q(300,5,'All three are up',A4b,tags=((225,330,'LEFT'),(372,170,'MIDDLE'),(560,330,'RIGHT'))),
 P(301,315,5,'5. Photo',PH,'1/5 speed'),Q(316,7,'5. Photo',PH,'m5',big='A'),
 ('lock',11,'5. Where to aim',CL),
 P(-45,331,1,'Practice the rhythm',PR,'full speed',flash=1),P(-45,331,1,'Practice the rhythm',PR,'full speed',flash=1),('oak',3,'5830',['Good luck getting the record back.'])]
def cross(k):  # find the white cursor: brightest ring template near the middle
    return {137:(403,205),230:(283,248),278:(438,240),316:(319,238)}[k]
LAB={'m2':(137,'just above its head'),'m3':(230,'edge of the hill'),'m4':(278,'feet of the left one'),'m5':(316,'')}
def gen(s):
    """yields (image, repeats)"""
    if s[0]=='p':
        _,k0,k1,m,t,l,sp,kw=s
        for k in range(k0,k1+1):
            big=None
            if kw.get('flash'):
                for q,n in THR:
                    if q<=k<q+14: big='A'
            yield frame(k,t,l,None,sp,big=big),m
    elif s[0]=='h':
        _,k,sec,t,l,mk,kw=s
        if isinstance(mk,str): kk,lab=LAB[mk]; mk=(*cross(kk),lab,True)
        yield frame(k,t,l,mk,'',**kw),int(sec*60)
    elif s[0]=='oak': yield frame(None,s[2],s[3],img=Image.open('/tmp/g/e31.oak.png').convert('RGB')),int(s[1]*60)
    elif s[0]=='lock':
        c=Image.open('/mnt/project-files/pokemon/rapidash/cursor_lock.png').convert('RGB'); im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); c=c.resize((1240,round(1240*c.height/c.width)),Image.LANCZOS); im.paste(c,(20,80)); d.text((30,24),s[2],font=f32,fill=YE); y=476
        for t in s[3]:
            col=WH
            if t[0] in '+-': col={'+':GN,'-':RE}[t[0]]; t=t[1:]
            for q in wrap(d,t,F(28,0),1220): d.text((30,y),q,font=F(28,0),fill=col); y+=38
            y+=12
        yield im,int(s[1]*60)
def dur(s): return (s[2]-s[1]+1)*s[3] if s[0]=='p' else int(s[2]*60) if s[0]=='h' else int(s[1]*60)
if __name__=='__main__':
    if sys.argv[1]=='seg':
        a,b=int(sys.argv[2]),int(sys.argv[3])
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','2','/tmp/g/p%02d.mp4'%a],stdin=subprocess.PIPE)
        for s in SEG[a:b]:
            for im,n in gen(s):
                by=im.tobytes()
                for _ in range(n): p.stdin.write(by)
        p.stdin.close(); p.wait()
    if sys.argv[1]=='still':
        for i in eval(sys.argv[2]): im=list(gen(SEG[i]))[-1][0]; im.save('/tmp/g/s%02d.png'%i)
    if sys.argv[1]=='audio':
        w=wave.open('/tmp/g/e31.wav'); sr,ch=w.getframerate(),w.getnchannels(); G=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,ch)[:,:2]; T=sum(map(dur,SEG)); out=np.zeros((int(T*sr/60)+sr,2),np.float32); t=0
        def click(at,f=1500,v=9000): n=int(.05*sr); q=np.arange(n)/sr; i=int(at*sr/60); out[i:i+n]+=(v*np.sin(2*np.pi*f*q)*np.exp(-q*70))[:,None]
        for s in SEG:
            if s[0]=='p':
                if s[3]==1:
                    i=int((S0+s[1])*sr/60); n=int(dur(s)*sr/60); fl=s[7].get('flash'); o=int(t*sr/60); out[o:o+n]+=G[i:i+n]*(.35 if fl else .8)
                    if fl:
                        for q,_ in THR: click(t+q-s[1])
                        click(t-s[1],900)
            elif s[0]=='h' and s[6].get('big'): click(t)
            t+=dur(s)
        o=wave.open('/tmp/g/a.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); o.writeframes(np.clip(out,-32000,32000).astype(np.int16).tobytes()); print('total',T/60,'s')
