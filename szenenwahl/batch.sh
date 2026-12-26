# batch.sh ID... : je Variante Ton + Bild als Vorschau-Clip
S=/tmp/claude-0/s/469698092298/scratchpad; PY=$S/q/v/bin/python
one(){ V=$1; D=$S/v/w/$V; mkdir -p $D; cd $D; for f in scene.js render.js build.py music.py A.woff2 B.woff2 B2.woff2 cuts.json; do ln -sf ../../$f .; done
 OMP_NUM_THREADS=1 $PY build.py $V > b.log 2>&1 && OMP_NUM_THREADS=1 $PY music.py >> b.log 2>&1 || { echo FAIL $V; tail -3 b.log; return; }
 node render.js seg 0 1 >> b.log
 ffmpeg -v error -y -i seg0.mp4 -i mix.wav -vf scale=720:-2 -c:v libx264 -preset medium -crf 25 -pix_fmt yuv420p -threads 1 -af loudnorm=I=-14:TP=-2:LRA=11 -ar 48000 -c:a aac -b:a 128k -shortest -movflags +faststart ../../page/$V.mp4
 ffmpeg -v error -y -ss $(python3 -c "import json;d=json.load(open('timing.json'));l=d['lines'][-1 if '$V'[0] in '2678' else 0];print((l['s']+l['e'])/2)") -i seg0.mp4 -frames:v 1 -vf scale=480:-2 -q:v 4 ../../page/$V.jpg; echo ok $V $(head -1 b.log); }
export -f one; export S PY; printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'one {}'
