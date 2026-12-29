import sys; sys.path.insert(0,'/root/w/t'); from libj import *
e=J('kj'); e.step(); e.load(O+'jf.st'); print(e.cnt(),[e.photo(j)[1][0] for j in range(e.cnt())])
def wait(k):
    for _ in range(k): e.step()
e.step('Start'); wait(40); e.step('',0,80); e.step('',0,80); wait(20); e.step('A')
for s in range(1,11):
    wait(58); e.shot(O+'kj%02d.png'%s); e.step('A') if s in(4,5,6,7,8) else e.step()
e.close()
