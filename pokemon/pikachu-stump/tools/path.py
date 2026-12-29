import re,numpy as np
PA={0:[],1:[]}
for l in open('/srv/bz/k/a0.out'):
    if l.startswith('SAVE'): continue
    q=re.findall(r"\('(2ec00|30e58)', \[([-\d., ]+)\], ([\d.]+), ([\d.]+), '\w+', '(\w+)', (\d), \d, 1, ([\d.]+)\)",l)
    for o,p,y,t,a,s,u in q:
        if a=='10d410': PA[0 if o=='2ec00' else 1].append((float(u),*map(float,p.split(',')),float(y)))
