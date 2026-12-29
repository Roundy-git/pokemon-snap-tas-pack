# tri.sh "<yaw list expr>" pit kA  spec1 spec2 spec3
Y="$1"; Q=$2; K=$3; shift 3; B="k1=8,y1=65,k2=131,a2=(0,.08),k3=206,a3=(1.0,0),turn=250,kend=314,k4=275,lk=0"; i=0
for v in "$@"; do i=$((i+1)); (timeout 40 python3 hm.py z$i 0 0 1 20 "dict(dict($B),$v)" >z$i.o 2>&1; timeout 75 python3 land.py z$i 0 z$i $K "[(y,$Q) for y in $Y]" >ldz$i.o 2>&1) & sleep 1.5; done; wait
i=0; for v in "$@"; do i=$((i+1)); echo "== $v"; python3 lapr.py z$i; grep -v last ldz$i.o; done
