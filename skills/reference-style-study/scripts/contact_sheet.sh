#!/usr/bin/env bash
# Usage: contact_sheet.sh VIDEO OUT.jpg [COLS] [ROWS]
# Samples COLS*ROWS frames evenly across the video, stamps each with its timestamp,
# and tiles them. Needs ffmpeg built with drawtext (fontconfig) for the timestamps.
set -euo pipefail
in="$1"; out="$2"; cols="${3:-8}"; rows="${4:-3}"
n=$((cols*rows))
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
fps=$(python3 -c "print($n/$dur)")
ffmpeg -nostdin -v error -y -i "$in" -vf \
 "fps=$fps,scale=240:-2,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black,tile=${cols}x${rows}:padding=4:color=white" \
 -frames:v 1 "$out"
echo "$out"
