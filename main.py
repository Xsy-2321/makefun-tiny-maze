import os
from collections import deque
E=os.getenv
i=E('MAKEFUN_INPUT_DIR','/input');o=E('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(i)[0];t=open(i+'/'+n).read().split();p=1;a=[]
for _ in range(int(t[0])):
 R,C=map(int,t[p:p+2]);p+=2;W=C+2;g='#'*W
 for x in t[p:p+R]:g+='#'+x+'#'
 p+=R;g+='#'*W
 s,e=g.index('S'),g.index('E');d=[-1]*len(g);d[s]=0;q=deque([s])
 while q:
  u=q.popleft()
  for v in u-1,u+1,u-W,u+W:
   if g[v]!='#' and d[v]<0:d[v]=d[u]+1;q.append(v)
 a.append(str(d[e]))
open(o+'/'+n[:-2]+'out','w').write('\n'.join(a)+'\n')
