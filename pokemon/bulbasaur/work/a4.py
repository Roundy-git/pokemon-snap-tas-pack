from G import *
g=P('a4'); e=g.e; g.load('Ar60'); LOG=[]; g.on=lambda s:LOG.append(full(s))
throw_to(g,860,-2960); ride(g,130,'',26); 
print(g.desc()); e.shot('/srv/bz/w/bb3.png')
throw_to(g,1230,-3330); ride(g,170,'',34); g.save('t4a'); e.shot('/srv/bz/w/bb4.png')
throw_to(g,1230,-3330); ride(g,400,'',50)
pickle.dump(LOG,open('log4.p','wb')); e.close()
