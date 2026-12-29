# builds the movie: ride + photo (full_5120.p) + Oak (end5120.p)
import sys,pickle; sys.path.insert(0,'/mnt/project-files/bizhawk'); import mkbk2
M={'C_Up':'CU','C_Down':'CD','C_Left':'CL','C_Right':'CR'}
L=pickle.load(open('full_5120.p','rb'))[0]+pickle.load(open('end5120.p','rb'))+[('',0,0)]*60
mkbk2.write('/srv/bz/w/Zubat5120.bk2',[mkbk2.line(' '.join(M.get(b,b) for b in x[0].split()),x[1],x[2]) for x in L],author='Roundy')
