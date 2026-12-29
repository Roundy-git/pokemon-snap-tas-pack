from pol import *
c=[(t,[round(x,1) for x in TAB['c'][t][0]],round(TAB['c'][t][2],1)) for t in range(722,734)]; print(c[::2]); print([(t,round(TAB['a'][t][0][2],1)) for t in range(628,650,3)],[(t,TAB['e'][t][3],round(TAB['e'][t][2],1)) for t in range(868,890,3)])
