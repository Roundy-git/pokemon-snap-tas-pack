from g import *
g=G('cap'); g.load('B1'); print(W(g.z),g.z.m,g.z.thr,'T',g.T())
for i in range(40): g.step('')
for i in range(3): g.step('')
m=g.mons(); print(m[0]['x'],m[0]['z'],m[0]['an'],W(g.z),g.z.blk+g.z.m,g.err)
pickle.dump((bytes(g.z),m,g.items(),g.up),open('w_B1.p','wb')); g.save('B1n'); g.e.close()
