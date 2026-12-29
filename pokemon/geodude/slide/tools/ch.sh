# tag params ; ride then photos at b+205,207,209
cd /srv/bz; timeout 72 python3 p4.py $1 Nd150 "ap=4142,ts=210,late=1,k=1,ext=2,$2" >w/ch$1.txt 2>&1
b=$(python3 -c "import pickle;print(pickle.load(open('j/Q$1.p','rb'))[4])")
timeout 60 python3 f1.py $1 2.75 -.02 "($((b+205)),$((b+207)),$((b+209)))" >>w/ch$1.txt 2>&1
