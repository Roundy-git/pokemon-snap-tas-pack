from PIL import Image
import glob,sys
F=sorted(glob.glob(sys.argv[1])); I=[Image.open(f).convert('RGB').resize((320,240)) for f in F]; W=Image.new('RGB',(1280,240*((len(I)+3)//4)))
for i,m in enumerate(I): W.paste(m,(i%4*320,i//4*240))
W.save('/tmp/cl/sheet.png'); print(len(F))
