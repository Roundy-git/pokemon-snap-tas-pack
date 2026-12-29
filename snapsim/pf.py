from recp import *; import sys
n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
for f,d in frames(n):
    if f<a: continue
    if f>b: break
    r=parse(d); p=struct.unpack('>3f',r['mv'][12:24]); s=struct.unpack('>i',r['pl'][0x64:0x68])[0]
    print(f,r['T'],r['D'],'cur %x prs %x'%(r['cur'],r['prs']),r['ix'],r['iy'],'b',r['blk'],'m',round(r['moveTime'],6),'sp',struct.unpack('>2f',r['mv'][0x24:0x2c]),'pos',[round(x,2) for x in p],'eye',[round(x,2) for x in r['eye']],'tgt',[round(x,1) for x in r['tgt']],'rx',r['rx'],r['ry'],'stp',s,'p/y/d',round(r['pitch'],4),round(r['yaw'],4),round(r['dir'],4),'tsm',round(r['tsm'],6),'vib',round(struct.unpack('>f',r['pl'][0x58:0x5c])[0],3))
