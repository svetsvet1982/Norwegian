import sys
p=sys.argv[1]; drops=sys.argv[2:]
s=open(p).read()
L=s.split('\n')
out=[l for l in L if not any(l.startswith(d) for d in drops)]
open(p,'w').write('\n'.join(out))
