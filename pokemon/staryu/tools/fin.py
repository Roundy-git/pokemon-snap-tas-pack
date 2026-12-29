import sys,pickle; sys.path[:0]=['/mnt/project-files/bizhawk','/srv/st']; import mkbk2
M={'C_Up':'CU','C_Down':'CD','C_Left':'CL','C_Right':'CR'}
def full(x='X_i4.p'):
    L=pickle.load(open('/srv/st/root3.p','rb')); P=pickle.load(open('/srv/st/P3z1.p','rb')); X=pickle.load(open('/srv/st/'+x,'rb')); return L+P['log'][1:]+X['I'],X
def make(dst,tail,lead,x='X_i4.p'):
    L,X=full(x); Y=[('',0,0)]*lead+L+list(tail)
    for b in Y: assert all(w in M or w in ('A','B','Z','R','Start') for w in b[0].split()),b
    mkbk2.write(dst,[mkbk2.line(' '.join(M.get(b,b) for b in x[0].split()),x[1],x[2]) for x in Y],author='Roundy'); return len(Y)
