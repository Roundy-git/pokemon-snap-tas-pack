from bb import *
# ride.py tag state startlog startn end shotevery saves...
tag,st,lg,n0,end,ev=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); sv=[int(x) for x in sys.argv[7:]]
def ride(e,A=None):
    while e.n<end:
        e.step(*(A(e) if A else ()))
        if e.n%50==0:
            S=e.snap(); o=e.w(0x8004A9F4); ob=[]; k=0
            while o and k<40:
                k+=1; ud=e.w(o+0x58)
                if ud>>24==0x80: ob.append(e.w(ud))
                o=e.w(o+4)
            print(e.n,e.w(0x80040CF8),[round(x) for x in S['eye']],round(view(S)[0]),round(S['prog'],3),hex(S['blk'])[-5:],round(S['lat'],2),ob[:14],flush=True)
        if ev and e.n%ev==0: e.shot('/srv/bz/w/n%d.png'%e.n)
        if e.n in sv: e.save('/srv/bz/w/n%d.st'%e.n)
if __name__=='__main__':
    e=BB(tag); menu(e); e.load('/srv/bz/w/'+st); e.log=pickle.load(open('/srv/bz/w/'+lg,'rb'))[:n0]; e.n=n0
    ride(e); pickle.dump(e.log,open('/srv/bz/w/%s.log'%tag,'wb')); e.close()
