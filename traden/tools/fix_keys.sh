#!/bin/bash
# usage: fix_keys.sh src.txt  — build; drop WORDS/EXPR rows whose key is missing
f=$1
for i in $(seq 1 20); do
  out=$(python3 traden/tools/build_ep.py "$f" 2>&1)
  if echo "$out" | grep -q "key not found"; then
    k=$(echo "$out" | sed -n "s/.*key not found in turns: '\(.*\)'/\1/p")
    echo "drop: $k"
    python3 - "$k" "$f" <<'PY'
import sys
k,p=sys.argv[1],sys.argv[2]
L=open(p,encoding='utf-8').read().split('\n')
sec=None;o=[];hit=False
for l in L:
    if l.startswith('#'): sec=l
    if sec in('#WORDS','#EXPR') and l.split('|')[-1]==k: hit=True; continue
    o.append(l)
if not hit: print("NOT IN WORDS/EXPR (fix placeholder):",k); sys.exit(3)
open(p,'w',encoding='utf-8').write('\n'.join(o))
PY
    [ $? -eq 3 ] && break
  else echo "$out"; break; fi
done
