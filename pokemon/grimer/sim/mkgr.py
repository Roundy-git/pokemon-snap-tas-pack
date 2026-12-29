# builds the movie: ride + photo (FU.p) + Oak (oak_gr.p)
import sys,pickle; sys.path.insert(0,'/srv/bz'); import mkbk2
M={'C_Up':'CU','C_Down':'CD','C_Left':'CL','C_Right':'CR'}
O=pickle.load(open('oak_gr.p','rb')); O=O[:-190]
L=[tuple(q) for q in pickle.load(open('GR.p','rb'))[0]]+O+[('',0,0)]*150
mkbk2.write(sys.argv[1],[mkbk2.line(' '.join(M.get(b,b) for b in x[0].split()),x[1],x[2]) for x in L],author='Roundy'); print(len(L))
