# settings for every script here. set them as environment variables
import os,sys
BZ=os.environ.get('SNAP_BZ','/srv/bz')            # folder with biz.py (BizHawk driver)
W_=os.environ.get('SNAP_W',BZ+'/w')               # folder with the .State files
COURSE=os.environ.get('COURSE','river')           # uses ram_<COURSE>.bin (make it with dumpram.py)
RAM=os.environ.get('SNAP_RAM',W_+'/ram_%s.bin'%COURSE)
BLK=int(os.environ.get('BLK','1'))                # track section, counted from 0 (section 2 of the course = 1)
MLO,MHI=float(os.environ.get('MLO','0')),float(os.environ.get('MHI','1'))   # part of that section to list
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,BZ]
def so(n):
    c,o=HERE+'/%s.c'%n,HERE+'/%s.so'%n
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(c): assert os.system('gcc -O2 -ffp-contract=off -shared -fPIC -o %s %s -lm'%(o,c))==0
    return o
