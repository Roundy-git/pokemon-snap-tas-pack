import sys,math; sys.path.insert(0,'/tmp')
exec(open('/tmp/m.py').read().split("if __name__")[0])
def g(x,z):
    r=ground(x,z)
    if not r or r[2]==0: return (0,'none')
    A,B,C,D,s=r; return (-(A*x+B*z+D)/C, s[2:-2].rjust(6,'0'))
import collections
c=collections.Counter(); 
rows=[]
for z in range(0,72,2):
    row=[]
    for x in range(-34,24,2):
        h,s=g(x,z); c[s]+=1; row.append((h,s))
    rows.append((z,row))
print(c); syms={s:ch for s,ch in zip([k for k,_ in c.most_common()],'abcdefghijklmnop')}; print(syms)
print('x    '+''.join(f'{x:5d}' for x in range(-34,24,2)))
for z,r in rows: print(f'{z:4d} '+''.join(f'{h:4.0f}{syms[s]}' for h,s in r))
import struct
# rail: movementAnim list
g0=0x80102cc4-W
mv=w(g0+0x18)-W; print(hex(mv),[hex(w(mv+4*i)) for i in range(6)])
a=w(mv)-W if w(mv) else w(mv+4)-W
print([ (hex(w(a+4*i)),round(f(a+4*i),2)) for i in range(40)])
