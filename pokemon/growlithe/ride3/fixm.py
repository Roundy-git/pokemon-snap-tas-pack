from g import *
def fix(g):
    # small constant lag from the egg stop: take the road position from the game
    c=g.cart(); z=cpy(g.z); z.m=c['m']
    for k in range(3): z.eye[k]=c['eye'][k]; z.at[k]=c['at'][k]; z.pos[k]+=c['eye'][k]-g.z.eye[k]
    g.z=z; g.H=None
if __name__=='__main__':
    s,o=sys.argv[1:3]; g=G('fx'+o,50); g.load(s)
    for _ in range(4): g.step('')
    fix(g); E=[]
    for k in range(60): g.step(('C_Left','C_Right')[k//17&1] if k%17==0 else ''); E.append(round(g.last,3))
    print(E); g.e.close()
