import subprocess,real; from real import *; from PIL import Image,ImageDraw,ImageFont
O='/tmp/w/graveler_5980_run.mp4'
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s); f1=F(16)
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','640x540','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',O],stdin=subprocess.PIPE)
CUE=[(8,'Start of the section after the waterfall'),(45,'Flute press 1'),(52,'Wait about 1 second'),(73,'Flute press 2 (before they line up)'),(80,'Gravelers walk into the triangle'),(130,'Turn toward them, cart slides to its limit'),(318,'Hold Z, aim'),(342,'Shoot on the first frame the spin stops')]
class E2(Emu):
    def stop(s): super().stop()
def shot(e):
    w=C.c_int();h=C.c_int(); e.v.ReadScreen2(None,C.byref(w),C.byref(h),0); bf=(C.c_ubyte*(w.value*h.value*3))(); e.v.ReadScreen2(bf,C.byref(w),C.byref(h),0)
    g=Image.frombytes('RGB',(w.value,h.value),bytes(bf)).transpose(1); return g if g.size==(640,480) else g.resize((640,480))
hist=[]
orig=Emu.run
def run(self,cb):
    def c2(e):
        cb(e)
        if e.f<9: return
        g=shot(e); v=e.btn.value; im=Image.new('RGB',(640,540),(18,20,28)); im.paste(g,(0,0)); d=ImageDraw.Draw(im); X=10
        for n,m in(('A',0x80),('Z',0x20),('Flute',0x400)):
            on=bool(v&m); W=int(d.textlength(n,font=f1))+16; d.rounded_rectangle((X,496,X+W,526),6,fill=(60,150,90) if on else (40,44,56)); d.text((X+8,502),n,font=f1,fill=(255,255,255)); X+=W+6
        d.text((X+12,502),[t for k,t in CUE if k<=e.f][-1],font=f1,fill=(255,210,60))
        if 340<=e.f<=348: g.save(f'/tmp/w/sh/v9_{e.f}.png')
        b=im.tobytes(); ff.stdin.write(b)
        if e.f>=312: hist.append(b)
    orig(self,c2)
Emu.run=run
a=dict(tag='mv',load='g840.st',fl=[45,73],look=130,zoom=318,yaw=-3.0744,pit=.2545,tol=.0017,mn=8,shoot=[342],end=356)
L,ph=go(a); pickle.dump((a,L,ph),open('/tmp/w/re_mv.p','wb'))
for b in hist:
    for _ in range(5): ff.stdin.write(b)
ff.stdin.close(); ff.wait()
