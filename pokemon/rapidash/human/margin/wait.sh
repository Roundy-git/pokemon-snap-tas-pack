# wait.sh name spec : one setup, photos at several moments and aims
cd /tmp/r; timeout 40 python3 hm.py $1 0 0 1 20 "dict(dict($3),$2)" >$1.o 2>&1
python3 - "$1" <<'P'
import sys,re
s=open('/tmp/r/land.py').read()
s=s.replace("for ya,pa in eval(sys.argv[5]):","for ya,pa,kA in eval(sys.argv[5]):").replace("V.append((ya,pa)+recaim(b))","V.append((ya,kA)+recaim(b))").replace("time.time()-T>80","time.time()-T>62")
open('/tmp/r/landt.py','w').write(s)
P
timeout 85 python3 landt.py $1 0 $1 0 "[(y,-.03,k) for k in (320,326,332) for y in (.50,.515,.53)]" > $1.l 2>&1
