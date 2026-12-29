import pickle,mkp
t=pickle.load(open('oak1.p','rb'))+pickle.load(open('oak2.p','rb'))+[('',0,0)]*60
print(len(t),mkp.make('/srv/bz/w/Poliwag5930.bk2',t))
