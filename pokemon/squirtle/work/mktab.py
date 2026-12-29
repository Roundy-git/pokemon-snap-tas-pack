import pickle,numpy as np
T=pickle.load(open("swt.p","rb")); O=[0xeba58,0xed818,0xef5d8,0xf1398,0xf3158]; o='static const float HPOS[5][3]={'
hp={0xeba58:(-1108,231,3202)}
import pickle as P
R=P.load(open('sw_n.p','rb'))[0]; M={m['o']&0xfffff:m for m in R[6]}; o+=','.join('{%rf,%rf,%rf}'%(M[k]['x'],M[k]['y'],M[k]['z']) for k in O)+'};\n'; rows=[]
for k in O:
    t=T['n',k]; live=[i for i in t if t[i][9]&0xffff==0x36cc and i>0]; n=max(live)+1; A=np.zeros((n,7),np.float32); idx=sorted(live)
    d=np.array([[t[i][0],t[i][1],t[i][2],t[i][7][0]-t[i][8][0],t[i][7][1]-t[i][8][1],t[i][7][2]-t[i][8][2],t[i][4]] for i in idx])
    for c in range(7): A[:,c]=np.interp(range(n),idx,d[:,c])
    rows.append(A); print(hex(k),n,A[-1])
off=0; o+='static const int SWN[5]={'+','.join(str(len(a)) for a in rows)+'};\n'
for i,a in enumerate(rows): o+='static const float SW%d[][6]={'%i+','.join('{'+','.join('%.3ff'%x for x in r[:6])+'}' for r in a)+'};\n'
o+='static const float (*SWT[5])[6]={SW0,SW1,SW2,SW3,SW4};\n'; open('swt.h','w').write(o)
