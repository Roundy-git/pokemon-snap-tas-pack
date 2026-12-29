cd /tmp/r; . ./env.sh
while read n w; do WIN=$w python3 rr.py kick.st 5$((RANDOM%90+10)) z$n.pool 5 > z$n.log 2>&1; done <<X
A 4.70,4.77,4.75,-0.35
B 4.64,4.72,4.70,-0.5
C 4.73,4.83,4.81,-0.1
D 4.80,4.895,4.88,0.12
E 4.56,4.66,4.64,-0.7
X
