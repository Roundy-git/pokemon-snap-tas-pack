import pickle,sys,os,zipfile; sys.path.insert(0,'/srv/bz'); import tr
sfile,idx,ST,out=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4]
N=('',0,0); P=lambda f:pickle.load(open(f,'rb')); s3=P(sfile)[idx]; lg=s3[4]; a=max(i for i,l in enumerate(lg) if 'A' in l[0].split())
main=list(P('k3a.log'))+[N]*554+[N]*1173+list(P('/srv/bz/w/Fd.log'))+(list(P('/srv/bz/w/%s.log'%ST)) if ST!='-' else [])+lg[:a+1]
Q=[tr.parse(l) for l in zipfile.ZipFile('/mnt/project-files/pokemon/snorlax/bizhawk/Snorlax4080.bk2').read('Input Log.txt').decode('utf-8-sig').splitlines() if l.startswith('|')]
q=max(i for i in range(len(Q)) if 'Z' in Q[i][0].split() and 'A' in Q[i][0].split())
FULL=main+[('Z',0,0)]*7+Q[q+2:]; tr.make_bk2(out,FULL); pickle.dump((FULL,len(main),s3[-1][:0x3a0]),open(out+'.p','wb')); print('A frame',len(main),'total',len(FULL)); os.system('chown ubuntu '+out)
