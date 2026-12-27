#!/bin/bash
# Rebuild every episode markdown from its .src (keeps existing output filename).
cd "$(dirname "$0")/.."
for f in src/s*e*.src; do
  b=$(basename $f .src); s=${b:1:2}; e=${b:4:2}
  out=$(ls s$s/ep${e}_*.md 2>/dev/null | head -1)
  [ -z "$out" ] && { echo "no md for $b"; continue; }
  python3 tools/build_md.py $f $out >/dev/null || echo "FAIL $b"
done
