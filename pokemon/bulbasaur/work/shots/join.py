import pickle,sys
def chain(n):
    o=[]
    while n!='menu':
        p=pickle.load(open('/srv/bb/st/%s.p'%n,'rb')); o=list(p[0])+o; n=p[1]
    return o
def full(tag,itf):
    j=pickle.load(open(itf,'rb')); return chain(tag)+list(j[2]),j
