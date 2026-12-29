"""read a recording made by rec.lua"""
import numpy as np,struct
def frames(n):
    b=open(f'/srv/bz/w/rec_{n}/o.bin','rb').read(); o=0
    while o<len(b): s,f=struct.unpack('>II',b[o:o+8]); yield f,b[o+8:o+8+s]; o+=8+s
A=dict(T=0,D=4,seed=8,mv=12,pl=12+0x2c,ce=12+0x2c+0x110); A['inp']=A['ce']+0x118; A['cam']=A['inp']+12; A['blk']=A['cam']+24; A['vp']=A['blk']+0x1c; A['n']=A['vp']+0x20
def parse(d):
    f=lambda o,n=1:struct.unpack('>%df'%n,d[o:o+4*n]); i=lambda o,n=1:struct.unpack('>%di'%n,d[o:o+4*n]); r={}
    r['T'],r['D']=struct.unpack('>II',d[:8]); m=A['mv']; r['mv']=d[m:m+0x2c]; r['moveTime'],r['cp']=f(m,2); q=A['pl']; P=lambda a:q+a-0x80382C00
    r['blk']=i(A['blk'])[0]; r['pitch']=f(P(0x80382C0C))[0]; r['rx'],r['ry']=i(P(0x80382C14),2); r['tgt']=f(P(0x80382C1C),3); r['ax'],r['ay']=f(P(0x80382C28),2); r['tsm']=f(P(0x80382C44))[0]; r['sx'],r['sy']=f(P(0x80382CC0),2); r['yaw'],r['tds'],r['dir']=f(P(0x80382CC8),3)
    r['di']=i(P(0x80382C00))[0]; r['cur'],r['prs'],r['hld'],r['rel'],r['ix'],r['iy']=struct.unpack('>4H2b',d[A['inp']:A['inp']+10]); r['eye']=f(A['cam'],3); r['at']=f(A['cam']+12,3); r['persp']=f(A['vp'],8); r['pl']=d[q:q+0x110]; r['ceb']=d[A['ce']:A['ce']+0x118]
    n,k=i(A['n'],2); o=A['n']+8; r['items']=[]
    for _ in range(n): r['items'].append((i(o)[0],f(o+4,3),d[o+16:o+16+0x2c])); o+=16+0x2c
    r['mons']=[]
    Z=12+0x3c+0x60+0x10+0x38
    for _ in range(k): r['mons'].append(d[o:o+Z]); o+=Z
    return r
