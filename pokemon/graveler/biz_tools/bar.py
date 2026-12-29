import sys,zipfile,subprocess; from PIL import Image,ImageDraw,ImageFont
L=[l for l in zipfile.ZipFile('/srv/bz/w/fin.bk2').read('Input Log.txt').decode().splitlines() if l.startswith('|')][:5200]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15); C={}
B=[('Stick',None),('A',7),('B',6),('Z',5),('R dash',13),('Flute',9),('Start',4)]
def bar(x,y,b,t):
    k=(x,y,b,t)
    if k in C: return C[k]
    im=Image.new('RGB',(640,60),(18,20,28)); d=ImageDraw.Draw(im); d.ellipse((8,6,56,54),outline=(120,125,140),width=2); cx,cy=32+x*.22,30-y*.22; d.line((32,30,cx,cy),fill=(255,210,60),width=3); d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=(255,210,60)); X=68
    for n,i in B[1:]:
        on=b[i]!='.'; W=int(d.textlength(n,font=F))+12; d.rounded_rectangle((X,17,X+W,43),6,fill=(60,150,90) if on else (40,44,56)); d.text((X+6,21),n,font=F,fill=(255,255,255) if on else (130,135,150)); X+=W+5
    d.text((X+8,21),t,font=F,fill=(255,210,60)); C[k]=im.tobytes(); return C[k]
CUE=[(0,'Pick Valley'),(230,'Dash to the waterfall'),(1979,'Stop dashing'),(2080,'Flute twice'),(2166,'Turn, cart slides over'),(2476,'Zoom and aim'),(2600,'Shoot as spin ends'),(2690,'Quit and score')]
p=sys.stdout.buffer
for f,l in enumerate(L):
    q=l.split('|')[2].split(','); p.write(bar(int(q[0]),int(q[1]),q[2],[t for k,t in CUE if k<=f][-1]))
