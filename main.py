import glob
f,=glob.glob('/input/*');a=iter(open(f).read().split());o=[]
for _ in range(int(next(a))):
 r,c=int(next(a)),int(next(a));w=c+2
 g='#'*w+''.join('#'+next(a)+'#'for _ in range(r))+'#'*w
 q={g.index('S')};e=g.index('E');v=set(q);d=0
 while q and e not in q:
  q={x+y for x in q for y in(1,-1,w,-w)if g[x+y]!='#'}-v;v|=q;d+=1
 o+=str(d if q else-1),
open('/output/'+f.split('/')[-1][:-2]+'out','w').write('\n'.join(o))
