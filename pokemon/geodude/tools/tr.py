import sys,subprocess,struct,os,math; sys.path.insert(0,'/srv/bz'); import mkbk2
L=mkbk2.lines(); N=['DPad U','DPad D','DPad L','DPad R','Start','Z','B','A','C Up','C Down','C Left','C Right','L','R']
def parse(l): a=l.split('|')[2]; x,y,b=a.split(','); return ' '.join('"%s"'%0 if 0 else n.replace(' ','_') for n,c in zip(N,b) if c!='.'),int(x),int(y)
def run(state,start,trials,tag,make=None,t=110,shots={},movie='/srv/bz/w/orig.bk2'):
    """trials: {name:[(btn,x,y),...]} inputs from frame start"""
    c='/srv/bz/w/tc_%s.lua'%tag; o='/srv/bz/w/tr_%s.csv'%tag
    f=open(c,'w'); f.write('return {out="%s",state="%s",%strials={'%(o,state,'make=%d,'%make if make else ''))
    for k,v in trials.items(): f.write('{tag="%s",i={%s},s={%s}},\n'%(k,','.join('{"%s",%d,%d}'%q for q in v),','.join('[%d]="%s"'%z for z in shots.get(k,{}).items())))
    f.write('}}'); f.close(); os.system('chown ubuntu '+c)
    os.system('cp /srv/bz/w/trials.lua /srv/bz/w/trials_%s.lua; chown ubuntu /srv/bz/w/trials_%s.lua'%(tag,tag))
    if t: subprocess.run(['su','ubuntu','-c','BZT=%s /srv/bz/go.sh /srv/bz/w/trials_%s.lua %d %s'%(c,tag,t,movie)])
    ph={};lg={}
    for l in open(o):
        q=l.strip().split(',')
        if len(q)>2 and q[1]=='PHOTO': ph[q[0]]=bytes.fromhex(q[2])
        elif len(q)==10 and all(len(z)==8 for z in q[3:9]): lg.setdefault(q[0],[]).append((int(q[1]),int(q[2]),struct.unpack('>6f',bytes.fromhex(''.join(q[3:9]))),int(q[9])))
    return ph,lg
def view(E): d=[E[i+3]-E[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/20)

NM=['DPad_U','DPad_D','DPad_L','DPad_R','Start','Z','B','A','C_Up','C_Down','C_Left','C_Right','L','R']
def fmt(b,x,y):
    """(buttons, x, y) -> one line of the BK2 input log"""
    s=['.']*14
    for w in b.split(): s[NM.index(w)]='UDLRSZBAudlrlr'[NM.index(w)]
    return '|..|%5d,%5d,%s|'%(x,y,''.join(s))
def make_bk2(dst,inputs): mkbk2.write(dst,[i if isinstance(i,str) else fmt(*i) for i in inputs])
