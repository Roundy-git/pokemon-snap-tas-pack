from G import *
tag,pat,gap,i=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
g=P('q'+i); g.load(tag); T0=g.T; o=[]
for c in pat:
    g.step({'L':'C_Left','R':'C_Right'}[c]); ride(g,gap); o.append('%s y%.2f q%.4f l%.3f'%(c,view(g.e)[1],*g.q()))
print(tag,pat,gap,g.T-T0,o[0],o[-2],o[-1]); g.e.close()
