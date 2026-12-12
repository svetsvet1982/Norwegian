import sys
p=sys.argv[1]
d=set()
for a in sys.argv[2:]:
    x=a.split('-'); lo=int(x[0]); hi=int(x[-1]); d.update(range(lo,hi+1))
L=open(p).read().split('\n')
open(p,'w').write('\n'.join(l for i,l in enumerate(L,1) if i not in d))
print(len(d))
