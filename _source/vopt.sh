#!/bin/bash
# desktop (<=1280 wide) and mobile (<=640 wide) versions of every background video, no audio, fast start
cd /home/claude
for f in site/*.mp4; do
  n=$(basename "$f" .mp4)
  [ -f gen/vopt/$n.mp4 ] || ffmpeg -loglevel error -y -i "$f" -an -vf "scale='min(1280,iw)':-2:flags=lanczos,format=yuv420p" -c:v libx264 -preset medium -crf 30 -profile:v high -movflags +faststart gen/vopt/$n.tmp.mp4 && mv gen/vopt/$n.tmp.mp4 gen/vopt/$n.mp4
  [ -f gen/vopt/$n-m.mp4 ] || ffmpeg -loglevel error -y -i "$f" -an -vf "scale='min(640,iw)':-2:flags=lanczos,format=yuv420p" -c:v libx264 -preset medium -crf 31 -profile:v main -movflags +faststart gen/vopt/$n-m.tmp.mp4 && mv gen/vopt/$n-m.tmp.mp4 gen/vopt/$n-m.mp4
done
echo done
