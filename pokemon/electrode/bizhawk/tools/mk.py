import json,sys
R=eval(sys.argv[1]); [json.dump(R[i::3],open('/tmp/w/bz/q%d.json'%(i+1),'w')) for i in range(3)]
