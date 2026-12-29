from ns import *; from sl import aim_px; import subprocess
from PIL import Image,ImageDraw,ImageFont
OUT=sys.argv[1]; LIM=int(sys.argv[2]) if len(sys.argv)>2 else 10**9
F=lambda s,b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
f1,f2=F(15),F(15,True)
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','640x568','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); b=Bot(e); st=dict(ix=0,iy=0,P=None,note=''); t0=time.time(); O1=995; O2=1950; PLAN={3:(8,9),6:(0,-10)}
A_,B_,ST,DN=0x80,0x40,0x10,0xB0000000
R={420:A_,500:A_,580:A_,660:A_,740:A_,830:B_,880:DN,920:DN,970:DN*0,980:A_,1060:A_,1160:A_,1260:A_,1360:A_,1460:A_,1560:A_,1660:A_,1730:A_,1820:A_,1900:A_,1980:A_,2060:A_,2140:A_,2230:A_,2330:A_}
R.update({35:ST,95:DN,155:A_})
def draw(e,v,info):
    w=C.c_int();h=C.c_int(); e.v.ReadScreen2(None,C.byref(w),C.byref(h),0); bf=(C.c_ubyte*(w.value*h.value*3))(); e.v.ReadScreen2(bf,C.byref(w),C.byref(h),0)
    g=Image.frombytes('RGB',(w.value,h.value),bytes(bf)).transpose(1)
    if g.size!=(640,480): g=g.resize((640,480))
    im=Image.new('RGB',(640,568),(18,20,28)); im.paste(g,(0,0)); d=ImageDraw.Draw(im)
    s8=lambda q:q-256 if q>127 else q; x,y=s8(v>>16&255),s8(v>>24&255)
    d.ellipse((14,486,86,558),outline=(120,125,140),width=2); cx,cy=50+x*.4,522-y*.4; d.line((50,522,cx,cy),fill=(255,210,60),width=3); d.ellipse((cx-5,cy-5,cx+5,cy+5),fill=(255,210,60))
    d.text((98,490),f'stick {x:+d}, {y:+d}',font=f1,fill=(210,214,224))
    X=98
    for n,m in(('A',A_),('B',B_),('Z zoom',0x20),('Flute',CD),('Start',ST)):
        on=bool(v&m); W=int(d.textlength(n,font=f2))+16; d.rounded_rectangle((X,518,X+W,546),6,fill=(60,150,90) if on else (40,44,56)); d.text((X+8,523),n,font=f2,fill=(255,255,255) if on else (130,135,150)); X+=W+6
    for i,l in enumerate(info[:4]): d.text((400,484+i*20),l,font=f1,fill=(210,214,224))
    return im.tobytes()
def cb(e):
    if e.f==5: e.load('oak.st')
    if e.f<10: return
    f=e.f; v=0; info=[f'frame {f}']; n=-9
    if any(k<=f<k+3 for k in(30,150,300)): v=A_
    if any(k<=f-O1<k+3 for k in(20,80,140)): v=CD
    l=f-O2
    if st['P'] is None and f>600:
        S=snap(e); q=[q for q in S['p'] if q['id']==143]
        if q and abs(q[0]['P'][0]-SP[0])<1:
            q=q[0]; info.append(f'cart x {S["eye"][0]:.2f}')
            if q['ud'][32]==0x8017bb20: info.append(f'dance time {q["t"]:.1f}')
            if l>=12:
                E=S['eye']; n=round((q['t']-19.4)/.4) if q['ud'][32]==0x8017bb20 and q['t']>=19 else -9
                if l in(59,60,61): v|=CD
                if n<1:
                    at,_=aim_px(E,SP,41,40); d=[at[i]-E[i] for i in range(3)]; cy,cp=b.view(S); ey=wrap(math.atan2(d[0],d[2])-cy); ep=math.asin(d[1]/20)-cp
                    z=l>=124; g=500 if z else 170
                    if abs(ey)<.06: st['ix']=max(-40,min(40,st['ix']+ey*20))
                    if abs(ep)<.06: st['iy']=max(-40,min(40,st['iy']+ep*20))
                    cl=lambda q:int(max(-80,min(80,round(q)))); x=cl(-ey*g-st['ix']); y=cl(-ep*g-st['iy'])
                else: x,y=PLAN.get(n,(0,0)); z=True
                v|=((x&255)<<16)|((y&255)<<24)|(0x20 if z else 0)
                if n in(14,15): v|=A_
                if n>=20: st['P']=f; v=0
    elif st['P']:
        r=f-st['P']; v=next((bb for k,bb in R.items() if k<=r<k+3),0); 
        if r==25: pickle.dump([e.rd(0x800B0598,0x3a0)],open('/tmp/w/fin_movie.p','wb'))
    if 14<=n<=20 or (st['P'] and f-st['P']<35): info.append('photo: 793 of 949 px')
    e.btn.value=v
    if True:
        im=draw(e,v,info)
        for _ in range(45 if n==14 else 1): ff.stdin.write(im)
    if f%300==0: print(f,st['P'],round(time.time()-t0),flush=True)
    if (st['P'] and f-st['P']>2480) or f>LIM: e.stop()
e.run(cb); ff.stdin.close(); ff.wait()
