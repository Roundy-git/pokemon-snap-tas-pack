import sys; sys.path.insert(0,'/srv/bz'); import tr,pickle
def rd(f): return [(b.strip(),int(x),int(y)) for _,b,x,y in (l.strip('\n').split('|') for l in open(f))]
A=rd('/srv/bz/w/l.csv.in')[:1961]; B=rd('/srv/bz/w/rk.csv.in'); assert len(A)==1961
B[2570-1961]=('Z',12,0); BASE=(A+B)[:2632]
if __name__=='__main__':
    print(len(BASE),[i for i,b in enumerate(BASE) if 'A' in b[0].split()][-6:],BASE[2625:2632]); tr.make_bk2('/srv/bz/w/base.bk2',BASE+[('',0,0)]*300)
