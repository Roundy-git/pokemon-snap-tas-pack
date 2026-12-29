import sys,glob,pickle; from sa import *
sys.path.insert(0,'/srv/bz/score'); from score import prun
def rec(x):
    e=eye(x['m'],x['cp'],x['y']); return record(3,3,e,at_of(e,x['w'],x['p']),[dict(id=11,anim=a,time=float(t),pos=(P[k][0],yk(k,(a,t,h)),P[k][1]),yaw=P[k][2]) for k,(a,t,h) in enumerate(x['S'])])
if __name__=='__main__':
    B=[]
    for f in glob.glob(sys.argv[1]+'_*.p'): B+=pickle.load(open(f,'rb'))
    B.sort(key=lambda b:-b[0]); B=B[:int(sys.argv[2])]
    for (q,x),r in sorted(zip(B,prun([rec(x) for q,x in B])),key=lambda z:-z[1]['score']):
        e=eye(x['m'],x['cp'],x['y']); print('game',r['score'],'sim',q,'eye',[int(v) for v in e],'pit%.0f'%math.degrees(x['p']),'m%.3f cp%.2f'%(x['m'],x['cp']),'same',r['same'],'clr',r['clr'][:4],'tot',r['tot'][:4],[(a,t,int(yk(k,(a,t,h)))) for k,(a,t,h) in enumerate(x['S'])])
