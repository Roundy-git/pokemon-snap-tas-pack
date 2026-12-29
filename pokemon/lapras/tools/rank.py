from ev import *; import json,glob
nd={k:s for l,k,s in json.load(open('nodes.json'))}
# bonus tables, tent refined: exact optimum t3~96-115,t4~97-114
O=[]
for fn in glob.glob('s6/*.p'):
    m,k=os.path.basename(fn)[:-2].split('_'); k=int(k); b,r=pickle.load(open(fn,'rb'))
    if 5 not in b: continue
    A=best(r,b[5][0],*((202,400) if m[0]=='R' else (600,1090)))
    nat={'RF':(196,240),'RS':(245,298),'RB':(330,395),'NF':(600,700)}[m]
    n=max([x for x in A if nat[0]<=x[1]<=nat[1]]); O.append((n,max(A),m,k,nd.get(k)))
print('n',len(O)); print('NATURAL')
for o in sorted(O,key=lambda o:-o[0][0])[:12]: print([round(x) for x in o[0]],o[2:])
print('ANY')
for o in sorted(O,key=lambda o:-o[1][0])[:14]: print([round(x) for x in o[1]],o[2:])
