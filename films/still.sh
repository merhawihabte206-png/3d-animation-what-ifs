#!/bin/bash
# ./still.sh <story> t1 t2 ...   -> stories/<story>/out/grid.jpg
cd "$(dirname "$0")"; n=$1; shift
timeout 100 xvfb-run -a -s "-screen 0 640x480x24" .venv/bin/python -m engine still stories/$n --at "$@" 2>&1 | grep -v llvmpipe | tail -12
