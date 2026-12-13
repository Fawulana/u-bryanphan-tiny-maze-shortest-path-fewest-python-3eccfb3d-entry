import os;f,=os.listdir('/input');a=[*open('/input/'+f)][1:];w=open('/output/'+f[:-2]+'out','w')
while a:
 r,c=map(int,a.pop(0).split());g=''.join(a[:r])+'#'*c;a=a[r:];d={g.find('S'):0};q=[*d]
 for x in q:
  for n in x-1,x+1,x-c-1,x+c+1:
   if g[n]>'#'and n not in d:d[n]=d[x]+1;q+=n,
 print(d.get(g.find('E'),-1),file=w)