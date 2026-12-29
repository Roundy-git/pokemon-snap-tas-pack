for i in 0 1 2; do timeout 118 python3 y6.py $i "$1" "$2" 2>&1 & sleep .5; done; wait; pkill -f "br_p[012]/srv.lua"; true
