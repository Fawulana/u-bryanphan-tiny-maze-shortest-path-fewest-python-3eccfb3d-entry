import os
f=os.listdir('/input')[0]
a=iter(open('/input/'+f).read().split()[1:]);o=''
for r in a:
 r,c=int(r),int(next(a))+2
 g='#'*(c+1)+'##'.join(next(a)for _ in range(r))+'#'*(c+1)
 d={g.find('S'):0};q=[*d]
 for x in q:
  for n in x-1,x+1,x-c,x+c:
   if g[n]>'#'and n not in d:d[n]=d[x]+1;q+=n,
 o+=f"{d.get(g.find('E'),-1)}\n"
open('/output/'+f[:-2]+'out','w').write(o)