#!/bin/bash
# one render worker: takes the next approved part nobody has taken, until q/stop exists. Start as many as there are free CPUs.
cd /home/user/long/eng
while [ ! -e q/stop ]; do
  got=
  while read -r p; do [ -n "$p" ] && mkdir "q/lock/$p" 2>/dev/null && { got=$p; break; }; done < q/approved.txt
  [ -z "$got" ] && { sleep 15; continue; }
  nice -n 8 .venv/bin/python rend.py 1 "$got" >> q/log.txt 2>&1 || echo "$got FAILED" >> q/log.txt
done
