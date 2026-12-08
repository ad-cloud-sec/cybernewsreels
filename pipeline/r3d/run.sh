#!/bin/bash
cd "$(dirname "$0")"; mkdir -p out
for i in 0 1 2 3; do python3 reel3d.py chunk $i 4 > out/chunk$i.log 2>&1; done
python3 reel3d.py join 4 > out/join.log 2>&1
echo ALLDONE > out/status
