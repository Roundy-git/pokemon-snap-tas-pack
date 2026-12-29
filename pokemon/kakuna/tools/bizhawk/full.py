from lib import *
PH=0x800B0598
A=pickle.load(open('r1.p','rb'))[1][:533]; pre,O,sc=pickle.load(open(sys.argv[1],'rb')); b=max(range(len(O)),key=lambda i:sc[i]); print('want',sc[b])
o=[o for o in pickle.load(open('w0.p','rb')) if o[0]=='0.76/0.97/178'][0]; pre=o[3][:len(o[3])-len(o[1])]
Q=[tuple(x) for x in A]+[('R',0,0)]*(1998-474)+[tuple(x) for x in pre]+[tuple(x) for x in O[b][2]]
pickle.dump(Q,open('full_in.p','wb')); e=Biz('full',secs=280); t0=time.time(); S={}
for i,q in enumerate(Q):
    if i in(533,1524+533,1524+533+len(pre),len(Q)-1): s=st(e); print(i,s['ls'],round(s['k']+s['p'],5),round(s['c'],3),round(s['yaw'],4),hex(s['seed']))
    e.step(*q)
p=e.rd(PH,0x3a0*4); n=[p[j*0x3a0:(j+1)*0x3a0] for j in range(4)]; print('match',[x==O[b][3] for x in n],round(time.time()-t0)); e.save('/srv/bz/w/full_end.State'); e.shot('/srv/bz/w/full_end.png'); e.close()
