from p5 import *; import inspect
s=inspect.getsource(shoot).replace("near=abs(ex)","print(i,'view %.2f %.2f'%(yw,pt),'mod %.2f %.2f'%m,'res %.2f %.2f'%res,'want %.2f %.2f'%(yaw,th),'ex %.2f ey %.2f'%(ex,ey),'x %d y %d'%(x,y),'rx',srx(),sry()); near=abs(ex)",1)
exec(s)
c=C3('tr',{1:(930,-220,260),2:(800,1380,75),3:(-253.5,2920,50,-.3,.55)}); c.load(pickle.load(open('v3e.p','rb'))); p=P5(c); print(shoot(c,p,3,verbose=2)); c.e.close()
