from G import *
E=(638,103,-735); cv=(3.25,-.38,-7.45); y=math.atan2(600-638,-2747+735)
print(ground(600,-2747),ground(638,-735),ground(700,-2300),[hex(F.x) if 0 else 0])
for p in np.arange(-.2,.6,.1): print(round(p,2),fly(E,vel(E,y,p,cv),1,[(600,149,-2747,90)]))
