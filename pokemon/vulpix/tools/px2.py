exec(open('px.py').read().rsplit("r=pickle",1)[0])
r=pickle.load(open('/srv/v/ring_W_4.p','rb')); st=dict(max(r,key=lambda q:q[0])[1]); far=(st['p'][2][0]+3000,st['p'][2][1]+3000); e=st['eye']; d=340; c=(e[0]+d*math.sin(1.55),e[2]+d*math.cos(1.55)); vd=math.atan2(c[0]-e[0],c[1]-e[2])
print('static const float PXT[8][16]={')
for a,ts in [(0,[5,25]),(1,[5,25]),(2,[5,20]),(3,[3,8,12]),(4,[8,20,45]),(5,[2,8]),(6,[5,20,40]),(7,[5,20,30,45])]:
    o=[]
    for k in range(16):
        s_=0
        for t in ts:
            q=dict(st); q['p']=[c,far,far]; q['a']=[(a,float(t)),(7,30.),(7,30.)]; q['y']=[vd+k*math.pi/8,0,0]; q['v']=angles(e,(c[0],gh(*c)+30,c[1])); s,m=build(q); s_+=fast(s,e,at_of(e,*q['v']),m).clr[0]
        o.append(round(s_/len(ts)))
    print('{'+','.join(map(str,o))+'},')
print('};')
