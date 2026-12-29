from cart import *; from recp import *
co=course('river'); q=co.start(); k=0
for f,d in frames('river3'):
    r=parse(d)
    if r['moveTime']>0:
        co.step(q,r['cur'],r['ix'],r['iy']); k+=1
        if k in(1,2,60,200): print(k,q.eye[1],r['eye'][1])
        if k>200: break
