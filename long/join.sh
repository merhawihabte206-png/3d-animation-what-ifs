#!/bin/bash
# join.sh out.mp4 sound.wav part...: joins the finished parts and adds the sound, then checks picture and sound length
set -e; cd /home/user/long/eng; o=$1; w=$2; shift 2; l=$(mktemp)
for p in "$@"; do [ -s stories/$p/out/pic.mp4 ] || { echo "missing $p"; exit 1; }; echo "file '$PWD/stories/$p/out/pic.mp4'" >> $l; done
ffmpeg -v error -y -f concat -safe 0 -i $l -i "$w" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$o"
ffprobe -v error -show_entries stream=codec_type,width,height,duration,nb_frames -of csv=p=0 "$o"; ls -la "$o" | awk '{print $5/1e6" MB"}'
