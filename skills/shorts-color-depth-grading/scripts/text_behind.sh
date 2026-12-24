#!/usr/bin/env bash
# Text behind the subject, with grade and front captions. Tested 18 Dec 2026.
# Usage: text_behind.sh IN.mp4 MASK.mkv BEHIND.ass FRONT.ass FONTS_DIR OUT.mp4 [LUT.cube]
# Layers, back to front: graded footage -> BEHIND.ass text -> person cut out with the mask
# -> FRONT.ass text (captions, accent words) -> vignette + grain.
set -euo pipefail
in=$1; mask=$2; behind=$3; front=$4; fonts=$5; out=$6; lut=${7:-}
grade="eq=saturation=1.0"
[ -n "$lut" ] && grade="lut3d=file=$lut:interp=tetrahedral"
ffmpeg -nostdin -v error -y -i "$in" -i "$mask" -filter_complex "\
[0:v]$grade,split[g1][g2];\
[g1]ass=$behind:fontsdir=$fonts[bg];\
[1:v]format=gray,gblur=sigma=2[m];[g2][m]alphamerge[fg];\
[bg][fg]overlay=format=auto,ass=$front:fontsdir=$fonts,vignette=angle=PI/5,noise=alls=6:allf=t,format=yuv420p[v]" \
 -map "[v]" -map "0:a?" -c:v libx264 -crf 18 -preset veryfast -c:a copy "$out"
echo "$out"
