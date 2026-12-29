from g import *
for s in ('egg1','p486','q17','a_2_0'):
    g=G('er',50); g.load(s)
    for _ in range(3): g.step('')
    c=g.cart(); z=g.z
    print(s,g.last,z.blk+z.m-c['blk']-c['m'],z.cp,c['lat'],np.array(z.eye[:])-c['eye'],np.array(z.at[:])-z.eye[:]-np.array(c['at'])+c['eye'],z.zoom,z.vib,z.vibph); g.e.close()
