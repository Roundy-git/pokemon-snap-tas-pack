import sys; from join import *
r,o,seg=chain('OAK3'); L=pickle.load(open('st/A1.root','rb'))
def make(dst,lead,gaps=()):
    # gaps: segment names before which one blank/previous step is inserted
    Y=[('',0,0)]*lead+list(L)
    for n,p,k in reversed(seg):
        if p in gaps: Y.append(('R' if p[0] in 'ABDZ' else '',0,0))
        Y+=list(pickle.load(open('st/%s.p'%n,'rb'))[0])
    mkbk2.write(dst,[mkbk2.line(' '.join(M.get(q,q) for q in x[0].split()),x[1],x[2]) for x in Y],author='Roundy'); return len(Y)
if __name__=='__main__':
    for l in (0,1): print(l,make('/srv/bz/w/cl%d.bk2'%l,l))
