import sys
s=open('evo3.py').read().replace('evo2_1.p','evo3_2.p').replace('X=[rnd() for _ in range(3000)]','X=[mut(z[2],.7) for z in P0[:25] for _ in range(60)]').replace('s=1.','s=.6').replace('t0>92','t0>80')
exec(s)
