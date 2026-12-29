from G import *
tag,pat,i=sys.argv[1],sys.argv[2],sys.argv[3]
g=P('q'+i); g.load(tag); T0=g.T; o=[]
for c in pat:
    g.step({'L':'C_Left','R':'C_Right','-':''}[c]); ride(g,17); o.append('%s y%.2f q%.4f l%.3f'%(c,view(g.e)[1],*g.q()))
print(tag,pat,g.T-T0); print(' | '.join(o)); g.e.close()
