#!/bin/bash
# usage: chk.sh file -> prints turn count
awk '/^#TURNS/{f=1;next}/^#WORDS/{f=0}f&&/\|/&&!/^## /{n++}END{print n}' "$1"
