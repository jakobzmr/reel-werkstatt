#!/bin/bash
# mix.sh out.m4a a.wav b.wav c.wav : aneinander, Raumklang Kueche, leicht verdichtet
o=$1; shift; n=$#; a=(); f=""; i=0; for w in "$@"; do a+=(-i "$w"); f+="[$i]aresample=48000,aformat=channel_layouts=mono,silenceremove=start_periods=1:start_threshold=-45dB,apad=pad_dur=0.7[a$i];"; i=$((i+1)); done
for((k=0;k<n;k++)); do f+="[a$k]"; done
ffmpeg -v error -y "${a[@]}" -f lavfi -i "anoisesrc=c=brown:a=0.006:r=48000:d=40" -filter_complex "${f}concat=n=$n:v=0:a=1,highpass=f=90,equalizer=f=250:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1.2:g=-2,lowpass=f=10500,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,aecho=0.9:0.75:11|19|31|47:0.20|0.15|0.10|0.06[v];[v][$n]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5" -ar 48000 -b:a 192k "$o"
