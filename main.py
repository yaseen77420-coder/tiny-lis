import os
from bisect import*
f=os.listdir('/input')[0]
d=[*map(int,open('/input/'+f).read().split())]
p=1;r=''
for _ in range(d[0]):
 n=d[p];p+=1;s=[]
 for x in d[p:p+n]:
  j=bisect_left(s,x);s[j:j+1]=[x]
 p+=n;r+=f'{len(s)}\n'
open('/output/'+f[:-3]+'.out','w').write(r)