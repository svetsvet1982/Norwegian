import sys
p=sys.argv[1]; lines=sys.argv[2:]
s=open(p).read()
i=s.index("\n#WORDS")
s=s[:i].rstrip('\n')+"\n"+"\n".join(lines)+s[i:]
open(p,'w').write(s)
