from ann import *
def job(a): S,seed,side,md=a; r=run((seed,45,side,(-1900,150),md),S); return md,len(side),r[0],r[1]
if __name__=='__main__':
    J=[]
    for n,side in((1,[6]),(6,[0,1,3,4,5,6])):
        S=pickle.load(open('ann_%d.p'%n,'rb'))[0][1]
        J+=[(S,5,side,md) for md in(140,120)]
    with Pool(4) as p:
        for r in p.map(job,J): print('min distance',r[0],'poses',r[1],round(r[2]))
