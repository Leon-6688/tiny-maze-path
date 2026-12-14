import glob
p=glob.glob('/input/*')[0]
a=open(p).read().split();o=[];i=1
for _ in range(int(a[0])):
 r,c=map(int,a[i:i+2]);i+=2
 # '#' between rows stops left/right steps wrapping round
 g='#'.join(a[i:i+r]);i+=r;w=c+1;e=g.index('E')
 f=s={g.index('S')};d=0
 while f and e not in f:
  d+=1;f={y for x in f for y in(x-1,x+1,x-w,x+w)if 0<=y<len(g)and g[y]!='#'and y not in s};s|=f
 o+=str(d)if f else'-1',
open('/output/'+p[7:-2]+'out','w').write('\n'.join(o))
