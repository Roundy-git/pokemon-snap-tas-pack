from ph import *
SN=pickle.load(open(sys.argv[1],'rb'))
for t,k,s in [z for z in SN if len(sys.argv)<4 or str(z[1]) in sys.argv[3].split(",")]:
    if t in sys.argv[2].split(','):
        b=best(s,0x8d30,.425,-.026,.036,7,3); print(t,k,'p%.4f'%s['p'],b[0],'%.4f %.4f'%b[1:3],b[3:],flush=True)
