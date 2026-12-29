for j in $(seq $3 $4); do A=$(python3 -c "
import random,json;r=random.Random($1*100+$j);U=lambda m:r.randint(-m,m)
print(json.dumps(dict(tag='$2$1_$j',load='nd980.st',f0=978,fs=1006+U(3),r1=1521,ta=-100,tt=-45+U(10),cu=-6+U(4),uo=18+U(2),c1=109+U(2),sep=18+U(2),jy=round(r.gauss(0,.01),4),ph=30+U(15),ty=round(r.gauss(0,.002),5),tp=round(r.gauss(0,.002),5),shot=2291+r.choice([-1,0,0,1]))))")
echo "$A" > /tmp/w/nb$2$1_$j.arg; SMALL=1 timeout 60 xvfb-run -a python3 ng.py "$A" > /tmp/w/nb$2$1_$j.log 2>&1; done
