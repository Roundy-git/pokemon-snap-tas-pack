import pickle,math
R=pickle.load(open('cmp_c0.p','rb'))
for a,b in ((36,60),(100,150),(195,215)):
    for r in R[a:b]:
        print(r[0],r[1],[(i[0],i[1],(i[2][0]-500,i[2][1],i[2][2]-4000)) for i in r[3] if i[1]==1], [q[:2] for q in r[2]] if b<61 else '')
