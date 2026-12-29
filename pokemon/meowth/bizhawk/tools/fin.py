from s6 import *
L=[tr.parse(l) for l in tr.L]
ph=max(i for i in range(1131,1700) if 'A' in L[i][0].split() and 'Z' in L[i][0].split()); print('snorlax photo',ph,len(L)); print([(i,L[i]) for i in range(ph,len(L)) if L[i]!=('',0,0) and L[i]!=('Z',0,0)][:60])
J=pulse(P6(X,Y)); main=I[:S]+J[:A+2-S]
end=[('Z',0,0)]*6+L[ph+2:]
FULL=main+end; print(A,len(main),len(FULL))
if __name__=='__main__':
    tr.make_bk2('/srv/bz/w/fin.bk2',FULL+[('',0,0)]*120); __import__('os').system('chown ubuntu /srv/bz/w/fin.bk2')
