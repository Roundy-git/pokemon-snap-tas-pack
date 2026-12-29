import sys,pickle,math; sys.path.insert(0,'/srv/sim/s'); from lib import mons_of,view_of
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=0:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
B=open('rank.bin','rb').read(); recs=[B[i*0x3a0:(i+1)*0x3a0] for i in range(3)]+[pickle.load(open('ph_L4_5730.p','rb'))['b']]
T=["1. Placed by hand: 5900","2. Placed by hand, Feke's poses: 5860","3. Placed by hand, our poses: 5840","4. Real ride, our TAS: 5730"]
NM={2:'running to apple',3:'just hit',4:'knocked over',5:'knocked over',7:'eating',0:'idle'}; COL=['#ff9a5a','#5fd08a','#6aa0ff']
S=Image.new('RGB',(2*860,2*560+50),'#181a1f'); d=ImageDraw.Draw(S); d.text((16,12),'Left: the photo in the game.   Right: seen from above, cart at the bottom. Arrow = where the Vulpix faces. Ring = how close they can stand (102 apart).',font=F(19),fill='white')
for k,(r,t) in enumerate(zip(recs,T)):
    X,Y=(k%2)*860,50+(k//2)*560; d.text((X+16,Y+8),t,font=F(24,1),fill='white')
    if k<3: im=Image.open('/srv/bz/w/sp%d_oak1.png'%k).convert('RGB'); w,h=im.size; im=im.crop((int(w*.315),int(h*.205),int(w*.768),int(h*.655)))
    else: im=Image.open('/mnt/project-files/pokemon/vulpix/Vulpix5730_photo.png').convert('RGB'); w,h=im.size; im=im.crop((int(w*.095),int(h*.085),int(w*.905),int(h*.915)))
    S.paste(im.resize((420,315)),(X+16,Y+52))
    e,at,*_=view_of(r); f=math.atan2(at[0]-e[0],at[2]-e[2]); ms=[m for m in mons_of(r) if m['id']==37]; x0,y0,s=X+650,Y+525,1.02
    def P(x,z): dx,dz=x-e[0],z-e[2]; fw=dx*math.sin(f)+dz*math.cos(f); rt=-dx*math.cos(f)+dz*math.sin(f); return x0+rt*s,y0-fw*s
    h=math.radians(30/2*4/3*.985); 
    for a in(-h,h): d.line([(x0,y0),(x0+470*s*math.sin(a),y0-470*s*math.cos(a))],fill='#666',width=2)
    d.polygon([(x0-12,y0+14),(x0+12,y0+14),(x0,y0-8)],fill='#ffd84d'); d.text((x0+18,y0-6),'cart',font=F(16),fill='#ffd84d')
    ms.sort(key=lambda m:math.dist((m['pos'][0],m['pos'][2]),(e[0],e[2]))); L=[]
    for i,m in enumerate(ms):
        x,y=P(m['pos'][0],m['pos'][2]); D=math.dist((m['pos'][0],m['pos'][2]),(e[0],e[2])); R=51*s; d.ellipse([x-R,y-R,x+R,y+R],outline=COL[i],width=2); d.ellipse([x-13,y-13,x+13,y+13],fill=COL[i]); d.text((x-5,y-10),'ABC'[i],font=F(16,1),fill='black')
        q=P(m['pos'][0]+45*math.sin(m['yaw']),m['pos'][2]+45*math.cos(m['yaw'])); u=math.atan2(q[1]-y,q[0]-x); d.line([(x,y),q],fill=COL[i],width=4); d.polygon([(q[0]+9*math.cos(u),q[1]+9*math.sin(u)),(q[0]+9*math.cos(u+2.4),q[1]+9*math.sin(u+2.4)),(q[0]+9*math.cos(u-2.4),q[1]+9*math.sin(u-2.4))],fill=COL[i])
        L.append('%s  %s, %d from cart'%('ABC'[i],NM[m['anim']],round(D)))
    for i,l in enumerate(L): d.text((X+16,Y+385+i*30),l,font=F(20),fill=COL[i])
    print(t,L,[(round(m['pos'][0]),round(m['pos'][2])) for m in ms],'eye',[round(float(q)) for q in e])
S.save('/mnt/project-files/pokemon/vulpix/placements.png')
