from ch import *
tag,btn=sys.argv[1],sys.argv[2]; TG=[tuple(map(float,a.split(','))) for a in sys.argv[3:]]
b=Bot(tag,'r1N_2800.State'); s=b.st(); print(s['m'],s['T'],s['G'],s['yaw'],b.slow(s,(4138,-4154)))
if btn!='-': b.press(btn); b.wait(16); s=b.st(); print('after turn',s['T'],round(s['m'],3),'yaw',round(s['yaw'],2),'lat',s['lat'])
t0=time.time(); lk=None; last=(4138,-4154); i=0; nxt=0; n=0
def watch(b):
    global lk,last
    s=b.st(); p=b.slow(s,last)
    if p: last=(p['x'],p['z'])
    if p and (p['k']!=lk or s['T']%60<2): lk=p['k']; print(' ',s['T'],'m',round(s['m'],3),'lat',round(s['lat'],2),'S1',p['id'],hex(p['k']),round(p['x']),round(p['z']),'apples',b.apples(s),flush=True)
while time.time()-t0<88:
    if i<len(TG) and b.st()['T']>=nxt:
        ok,s,w=b.aim((TG[i][0],0,TG[i][1])); print('throw',i,ok,s['T'],round(s['m'],3),'d',round(w[2]),'pitch',w[1]); b.press('A'); b.save('%s_t%d'%(tag,i)); nxt=b.st()['T']+ (TG[i][2] if len(TG[i])>2 else 46); i+=1
    for _ in range(4): b.step()
    watch(b)
    if b.st()["m"]>2.45: break
b.e.shot('/srv/bz/w/%s_end.png'%tag); b.save(tag+'_end'); b.e.close()
