from B import *
L=lines()
def seqof(P,rs,rl=None):
    # P pause length; rs: frames after unpause when R starts; rl: optional release (start,len) after unpause
    tail=[list(x) for x in L[8111:8470]]
    for i in range(len(tail)):
        if rs is not None and 'Z' not in tail[i][0] and 'C_' not in tail[i][0]:
            tail[i][0]='R' if i>=rs and not(rl and rl[0]<=i<rl[0]+rl[1]) else ''
    return L[8000:8068]+[("",0,0)]*(P-1)+[L[8110]]+[tuple(x) for x in tail]
