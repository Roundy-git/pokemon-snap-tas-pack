import sys,pickle; sys.path[:0]=['/srv/bz','/srv/bb']; import mkbk2; from join import *
M={'C_Up':'CU','C_Down':'CD','C_Left':'CL','C_Right':'CR'}
def make(dst,tail,lead):
    L,j=full('N2_11','best/N2_11_6010.p'); X=[('',0,0)]*lead+L+list(tail)
    mkbk2.write(dst,[mkbk2.line(' '.join(M.get(b,b) for b in x[0].split()),x[1],x[2]) for x in X],author='Roundy'); return len(X)
if __name__=='__main__':
    for l in (0,1): print(make('/srv/bz/w/bt%d.bk2'%l,[('',0,0)]*300,l))
