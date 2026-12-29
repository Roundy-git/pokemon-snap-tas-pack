from p5 import *
# one more stall turn from Lc, so that the zoom starts from the backward view
c=C3('Lt',{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open('Lc.p','rb'))); p=P5(c)
for a in (0,1): c.load(pickle.load(open('Lc.p','rb'))); tight_turn(p,a); print(info(c),view(c.e)); pickle.dump(c.save('t%d'%a),open('Lt%d.p'%a,'wb'))
c.e.close()
