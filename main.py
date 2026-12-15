from glob import glob
f=glob('/input/*.in')
t=open(f[0]if f else 0).read().split();i=1;o=[]
for _ in' '*int(t[0]):
 r,c=map(int,t[i:i+2]);s='#'.join(t[i+2:i+2+r]);i+=r+2;c+=1;q=[s.index('S')];d=[-1]*len(s);d[q[0]]=0
 for x in q:
  for y in x-1,x+1,x-c,x+c:
   if len(s)>y>=0>d[y]and s[y]!='#':d[y]=d[x]+1;q+=[y]
 o+=[str(d[s.index('E')])]
open('/output/'+f[0].split('/')[-1][:-2]+'out','w').write('\n'.join(o))if f else print(*o,sep='\n')
