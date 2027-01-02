#!/bin/bash
# ./see.sh <part> [t1 t2 ...]   (waits its turn: 3 at a time)
cd "$(dirname "$0")"; mkdir -p /tmp/claude-0/s/823822745135/scratchpad/slots
while :; do for i in 1 2 3; do exec 9>/tmp/claude-0/s/823822745135/scratchpad/slots/$i; if flock -n 9; then timeout 150 env LP_NUM_THREADS=2 OMP_NUM_THREADS=1 xvfb-run -a -s "-screen 0 640x480x24" .venv/bin/python see.py "$@" 2>&1 | grep -v llvmpipe | tail -40; exit; fi; done; sleep 1; done
