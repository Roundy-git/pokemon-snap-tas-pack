from vs import *
import sys
a,b,st=map(int,sys.argv[1:4]); w=world(fake(a)); 
print([ (hex(m['o']),m['at'],AK.get(m['an']),hex(m['pf'])) for m in LOG[a][5][:3]],[(i['id'],i['st'],round(i['rest']),[round(q) for q in i['p']]) for i in LOG[a][6]])
for k in range(a+1,b+1):
    u=LL[k]; wstep(w,bits(u[0]),u[1],u[2])
    if (k-a)%st==0 or k<a+4: print(k,'S',[x[:5] for x in dsc(w)],'G',[(round(m['x'],1),round(m['z'],1),round(m['yaw'],2),AK.get(m['an']),round(m['at'],1)) for m in LOG[k][5][:3]])
