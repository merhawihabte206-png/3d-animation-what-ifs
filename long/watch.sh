#!/bin/bash
# watch.sh <part> [step seconds] : every <step> seconds one small picture of the finished video -> stories/<part>/out/watch-N.jpg (9 wide, 10 high)
p=$1; s=${2:-.5}; cd /home/user/long/eng/stories/$p/out || exit 1; rm -f watch-*.jpg
w=320:180; t=9x8; case $p in V*) w=180:320; t=14x5;; esac
nice ffmpeg -v error -y -i pic.mp4 -vf "fps=1/$s,scale=$w,tile=$t" -q:v 4 watch-%d.jpg; ls watch-*.jpg
