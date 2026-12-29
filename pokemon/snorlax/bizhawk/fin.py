from nat import *
from build import fmt
def seq(ev,n):
    v=[('',0,0)]*n
    for f,w,b,x,y in ev:
        for j in range(w): v[f+j]=(b,x,y)
    return v
if __name__=="__main__": g,ph=log('h11'); g=g[:2207]+[fmt(*q) for q in seq([(10,3,'B',0,0),(60,4,'',0,-100),(85,4,'',0,-100),(120,3,'A',0,0)]+[(f,3,'A',0,0) for f in range(200,2001,60)],2200)]
if __name__=="__main__": out='/mnt/project-files/pokemon/snorlax/bizhawk/Snorlax4080.bk2'; mkbk2.write(out,g); print(len(g),ph); os.system(f'cp {out} /srv/bz/w/new.bk2; chown ubuntu /srv/bz/w/new.bk2')
