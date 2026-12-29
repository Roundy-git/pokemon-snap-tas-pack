from fin import *
S=dict(r1=[(1092,-263,4.12,5),(899,1432,3.69,5),(-181,2958,6.07,0)],r2=[(964,-395,5.82,5),(881,1433,3.36,5),(-187,2948,6.28,0)])
if __name__=='__main__':
    J=[(P,a,1.32,1.42,s) for P in S.values() for a in(80,70,15,40) for s in(1,2)]
    with Pool(4) as p: O=p.map(h,J,chunksize=1)
    for j,o in zip(J,O): w=score(2,o[2])[2]; print([k for k in S if S[k]==j[0]],j[1],o[0],'p%.3f'%RK[int(o[2][0])],eye(o[2]).round(),w[:3,3].tolist(),w[:3,2].tolist())
