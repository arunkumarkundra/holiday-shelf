#!/bin/bash
# The box's wooden sounds, from VSCO 2 CE (CC0): bash sounds.sh <folder of the VSCO clone>
cd "$1"; O=$OLDPWD/../../open-me-slowly/sound; T="silenceremove=start_periods=1:start_threshold=-45dB"
f(){ ffmpeg -v error -y -i "$1" -af "$2" -ac 1 -ar 44100 -b:a 80k "$O/$3"; }
f "Percussion/Conga-HitN_v1_rr1_Sum.wav" "$T,asetrate=44100*0.8,aresample=44100,lowpass=f=1300,atrim=0:0.9,afade=t=in:d=0.004,afade=t=out:st=0.3:d=0.6,loudnorm=I=-20:TP=-3" knock.mp3
f "Percussion/Claves1_Hit_v1_rr1_Sum.wav" "$T,asetrate=44100*0.5,aresample=44100,lowpass=f=1800,lowpass=f=1800,atrim=0:0.5,afade=t=in:d=0.004,afade=t=out:st=0.1:d=0.4,loudnorm=I=-22:TP=-4" click.mp3
f "VSCO 1 Percussion/varWood/Camo's Shaker/shake1.wav" "$T,asetrate=44100*0.4,aresample=44100,lowpass=f=700,lowpass=f=700,lowpass=f=900,atrim=0:0.8,afade=t=in:d=0.03,afade=t=out:st=0.3:d=0.5,loudnorm=I=-24:TP=-5" slide.mp3
