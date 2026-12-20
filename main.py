import glob,re
f,=glob.glob('/input/*')
open('/output/%sout'%f[7:-2],'w').write(str(sum(map(int,re.findall('took=(\d+)ms',open(f).read())))))