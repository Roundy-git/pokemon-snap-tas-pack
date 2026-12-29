import sys,pickle,zipfile; sys.path.insert(0,'/mnt/project-files/bizhawk'); import mkbk2
mkbk2.SRC='/srv/pw/pw.bk2'
M={'C_Up':'CU','C_Down':'CD','C_Left':'CL','C_Right':'CR'}
def make(dst,tail,pre=1341):
    J=[(tuple(a)+(0,0))[:3] if a else ('',0,0) for a in pickle.load(open('J.p','rb'))]; X=mkbk2.lines()[:pre]+[mkbk2.line(' '.join(M.get(b,b) for b in x[0].split()),x[1],x[2]) for x in J+[(tuple(a)+(0,0))[:3] if a and isinstance(a[0],str) else ('',0,0) for a in tail]]
    mkbk2.write(dst,X,author='Icy, Roundy'); return len(X)
if __name__=='__main__':
    print(make(sys.argv[1],[('',0,0)]*300,int(sys.argv[2])))
