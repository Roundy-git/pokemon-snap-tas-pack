from jr import *
import pickle,sys
def show(j):
    t=j['tag']; print('==',t,j.get('lures')); print(' '.join(l.strip() for l in open(f'/tmp/w/{t}.txt') if 'throw' in l or 'apple' in l or 'Err' in l))
    try:L=pickle.load(open(f'/tmp/w/{t}.sq','rb'))
    except Exception as x: print(x);return
    for r in [r for r in L if r[0]>=400 and r[0]%j.get('pr',30)==0]: print('  ',r[0],[round(x) for x in r[1]],{n:[round(p[0]),round(p[2])] for n,p in sorted(r[2].items())},'ap',len(r[5]))
def go(js,n=4,to=100):
    q=list(js);act=[]
    while q or act:
        act=[p for p in act if p.poll() is None]
        while q and len(act)<n: act.append(launchj(q.pop(0),to)); time.sleep(.3)
        time.sleep(.2)
    for j in js: show(j)
K4={"end":470,"right":[232,262],"autod":[335,540],"gap":24,"focus":[[395,560,"E"]],"mar":{"C":35,"D":30,"E":50}}
if __name__=="__main__":

    B=dict(K4,resume='kk',end=600)
    go([dict(B,tag='q1',lures=[[380,470,-600,3800]]),dict(B,tag='q2',lures=[[395,470,-560,3750]]),dict(B,tag='q3',lures=[[380,470,-600,3800],[515,600,-250,4250]]),dict(B,tag='q4',lures=[[410,475,-600,3850]])])
