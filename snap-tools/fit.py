import pickle,glob,math
R=sum((pickle.load(open(f,'rb')) for f in glob.glob('/tmp/w/apl_*.p')),[])
Q=sorted((round(math.degrees(math.atan2(r['land'][0]+1921,897-r['land'][2])),1),r['stop'][0],r['stop'][2],r['end'],[round(v) for v in r['land']]) for r in R if r['land'] and r['end']!='hitA' and r['ran'])
for q in Q: print(*q)
