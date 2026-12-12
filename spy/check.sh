#!/bin/bash
# 사용: ./check.sh del1/ep01.md ...  — 턴 수(120)와 번호 연속성 검사
for f in "$@"; do
  nums=$(grep -oE '^[0-9]+\. \*\*' "$f" | grep -oE '^[0-9]+')
  n=$(echo "$nums" | wc -l)
  exp=$(seq 1 120)
  if [ "$n" -eq 120 ] && [ "$nums" == "$exp" ]; then echo "OK   $f (120)"; else echo "FAIL $f ($n turns)"; fi
  # 한국어 번역 누락 검사 (' / ' 구분자)
  grep -E '^[0-9]+\. \*\*' "$f" | grep -vc ' / ' | sed "s|^|  ' / ' 없는 줄: |"
done
