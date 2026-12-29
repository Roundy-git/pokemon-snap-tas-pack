from final2 import *
def rb(g): 
    q=best(g[13],g[14],150,main=2); return (q[0],)+g[1:8]+(q[1],q[2],q[3][1],q[3][2][:,3].tolist())+g[12:]
if __name__=='__main__':
    f_=sys.argv[1]; G=pickle.load(open(f_,'rb'))
    with mp.Pool(4) as p: G=p.map(rb,G)
    G.sort(key=lambda x:-x[0]); pickle.dump(G,open(f_,'wb'))
    for x in G[:8]: print('%.0f n%d %s L2 %d phi%.2f view %.2f %.2f main%d clr%s'%(x[0],x[4],x[5],x[6],x[7],x[8]%6.283,x[9],x[10]+1,x[11]),x[12],{k:v for k,v in x[15].items() if k==1})
