import sys; from w2 import *; 
rs=pickle.load(open(sys.argv[1],'rb')); DZ=float(sys.argv[2]) if len(sys.argv)>2 else 0
zb.L.setlim(0,len(zb.RAIL)-1); r=rs[0][3]
E0=struct.unpack('>3f',r[8:20]); r=r[:8]+struct.pack('>3f',E0[0],E0[1],E0[2]+DZ)+r[20:]
A=rs[0][2]
for lo_ in (39.6,49.5,59.4,69.3,79.2):
    o=[]
    for hl in (59.4,69.3,79.2,89.1,99,108.9,118.8,128.7):
        a=({'HL':(A[0]['HL'][0],0,hl),'HR':(A[0]['HR'][0],0,0),'LOW':(A[0]['LOW'][0],0,lo_)},'',A[2]); B,_=bestaim(r,a,1500); o.append(round(B[1]))
    print('DZ',DZ,'low',lo_,'HL59..129',o,flush=True)
