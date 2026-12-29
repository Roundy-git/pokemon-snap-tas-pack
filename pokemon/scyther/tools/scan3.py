exec(open('scan.py').read().split("if 1:")[0])
import sys
E1,PV=pickle.load(open('e1.p','rb'))[65]; n=0
for up in np.arange(46.5,54,.5):
    print(up,[(lambda h:'%d'%(h[2]) if len(h)>2 else '.' )(simA(*con(up,dx),65,130)) for dx in np.arange(-6,9,.5)])
