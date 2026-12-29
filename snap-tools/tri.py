from ren import ren; from s1 import *; import time; from PIL import Image
t0=time.time(); ph=[base]
q=(-1887,329,733)
for x in(-2135,-2112,-2090,-2070):
    E=eye_at(x); at,_=aim_px(E,q,34,20); ph.append(setf(base,8,*E,*at))
I=ren(ph); print(time.time()-t0); o=Image.new('RGB',(284*4*2,212*4+0))
W=[im.crop((265,101,549,313)) for im in I]; pickle.dump((ph,[w.tobytes() for w in W]),open('/tmp/w/tri.p','wb'))
o=Image.new('RGB',(568*3,424*2)); [o.paste(w.resize((568,424)),(i%3*568,i//3*424)) for i,w in enumerate(W)]; o.save('/tmp/w/A.png')
