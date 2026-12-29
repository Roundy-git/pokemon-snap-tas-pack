import sys,pickle,exec2
k,out=int(sys.argv[1]),sys.argv[2]; b,(f,g)=pickle.load(open(sys.argv[3] if len(sys.argv)>3 else 'RS.p','rb'))[k]; print('want',b,g[4:7],g[15],f); exec2.run(f.split('_')[1],g,out,view=(g[8]+b[1][0]+(float(sys.argv[4]) if len(sys.argv)>4 else 0),g[9]+b[1][1]+(float(sys.argv[5]) if len(sys.argv)>5 else 0)))
