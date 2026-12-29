from gp import *
for f in ('B11','B12','B13','A14'):
    m,best,_=pickle.load(open('gp_%s.p'%f,'rb')); s,q=best[0]; ci,i,j,oy,op=q; fl=1 if m=='A' else 2; g=3-fl; E=rail[ci]; P,an,_=tr[fl][i]; G,ga,h=tr[g][j]; dx,dy,dz=P[0]-E[0],P[1]+25-E[1],P[2]-E[2]
    r=mk(E,math.atan2(dx,dz)+oy,math.atan2(dy,math.hypot(dx,dz))+op,[(P,yaw(tr[fl],i),an,0x802700),(G,yaw(tr[g],j),ga,0x804701 if hex(h)[-3:]=='fe8' else 0x806700)]); x=prun([r])[0]
    print(f,s,'same',x['same'],'clr',x['clr'][:2],'tot',x['tot'][:2],'cart f',700+ci,'fly f',700+i,'other f',700+j,hex(h)[-3:])
