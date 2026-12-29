# runm.sh seconds seed json1 json2 ... (one process each, max 4)
cd /tmp/w/emu; T=$1; S=$2; shift 2; i=0; for J in "$@"; do i=$((i+1)); (ARP_SKIP=1 timeout $((T+45)) xvfb-run -a python3 full2.py $((S+i)) $T "$J" 2>&1 | grep -v ^LOG > /tmp/w/full_$((S+i)).txt)& sleep .3; done; wait
