exec(open('/tmp/m/g9.py').read().split('\nif __name__')[0])
def fy(x,z,p): E=RAIL[int(fidx(p))]; return math.atan2(E[0]-(x-500),E[2]-(z-4000))
if __name__=='__main__':
    t0=time.time(); G1=(870,-231,5.12,5); G2=(840,1380,5.09,5); T3=(-200,2900); J=[]
    X3=list(range(-640,-79,56)); Z3=list(range(2840,3141,50))
    for x in X3:
        for z in Z3:
            if ing(2,x,z) :
                for p in(1.325,1.345,1.365): J.append(((3,x,z),[G1,G2,(x,z,fy(x,z,p))],p,30,1))
    for p in(1.335,1.35):
        for x in range(660,1501,120):
            for z in range(-1080,481,120):
                if ing(0,x,z): J.append(((1,x,z),[(x,z,2.,5),G2,T3+(fy(*T3,p),)],p,30,1))
        for x in range(740,1341,100):
            for z in range(1150,1891,74):
                if ing(1,x,z): J.append(((2,x,z),[G1,(x,z,2.,5),T3+(fy(*T3,p),)],p,30,1))
    print(len(J),flush=True); B={}
    with Pool(3) as o:
        for r in o.imap_unordered(h,J,chunksize=4):
            k=r[2][0]; B[k]=max(B.get(k,(0,)),(r[1],r[0],r[2][2]))
    pickle.dump(B,open('ftab.p','wb')); print('done',time.time()-t0)
