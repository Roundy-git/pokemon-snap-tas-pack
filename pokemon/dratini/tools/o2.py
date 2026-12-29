from o1 import *
if __name__=='__main__':
    J=[]
    for my,fy,LL in [(238,45,3164),(238,261,3162)]:
        for TP in (3274,3276,3278):
            for p in(.074,.0765,.079,.0815,.084,.0865,.089):
                cl=eye(p-.0163,1.); J.append((p,my,fy,.5*(TP-LL)+.5,.4*(TP-3214)+.4,(cl[0],cl[2]),4.6,len(J),2))
    R=mp.Pool(4).map(go,J,chunksize=1)
    for a,o,n in sorted([r for r in R if r[1] is not None],key=lambda z:-z[1][12])[:16]: print('p%.4f my%d fy%d tm%.1f tf%.1f'%a[:5],int(o[11]),round(o[12]),'yaw %.3f pit %.3f M(%.0f,%.0f)'%(o[3],o[4],o[5],o[6]),'cl',int(o[13]),int(o[14]),'bob%.0f'%o[2],n)
