from lib import *
v=float(sys.argv[1]); e=Biz('cp'+sys.argv[1]); e.step(); e.load('/srv/bz/w/rivb_3.6.st'); T=[]
for i in range(900):
    fw(e,0x80366BA8,v); e.step('R'); a,m,c=prog(e)
    if i%4==0: T.append((a+m,c,pos(e)[2]))
    if a+m>5.12: break
pickle.dump(T,open('/tmp/w/cp%s.p'%sys.argv[1],'wb')); print(len(T),T[::12]); e.close()
