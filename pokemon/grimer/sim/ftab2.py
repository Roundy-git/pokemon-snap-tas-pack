exec(open('/tmp/m/g9.py').read().split('\nif __name__')[0])
def fy(x,z,p): E=RAIL[int(fidx(p))]; return math.atan2(E[0]-(x-500),E[2]-(z-4000))
if __name__=='__main__':
    t0=time.time(); B={}; J=[]
    for x in range(-460,-79,42):
        for z in range(2830,3011,36):
            if ing(2,x,z):
                for n,(p,t) in enumerate(((1.318,27),(1.335,29),(1.35,30),(1.35,31),(1.362,31))): J.append((('3',x,z),[(900,-231,5.12,5),(880,1370,5.09,5),(x,z,fy(x,z,p))],p,t,n+1))
    print(len(J),flush=True)
    with Pool(4) as o:
        for r in o.imap_unordered(h,J,chunksize=4): B.setdefault(r[2][0],[]).append((r[1],r[0],r[2][2],r[2][3]))
    pickle.dump(B,open('ftab2.p','wb')); X=sorted({k[1] for k in B}); print(X)
    for z in sorted({k[2] for k in B}): print(z,[int(max(B[('3',x,z)])[1]) if ('3',x,z) in B else 0 for x in X])
    print(time.time()-t0)
