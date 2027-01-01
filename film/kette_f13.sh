cd "$(dirname "$0")"; . ./env.sh; until grep -q ENDE fertig13.log 2>/dev/null; do sleep 2; done
Z=/home/user/polnische-baustelle
$PY final13.py fin13 1B 2B 3A 4A 5A && (cd fin13 && $PY ../music.py) && CRF=20 $CPY comp13.py fin13 fin13/v.mp4 fin13/cover.jpg && ffmpeg -v error -y -i fin13/v.mp4 -c:v libx264 -preset faster -crf 25 -maxrate 3800k -bufsize 7600k -threads 4 -pix_fmt yuv420p -c:a copy -metadata title="Die Kurwa-Kasse" -metadata comment="KI-generiert" -movflags +faststart $Z/Reel10_Die-Kurwa-Kasse.mp4
ls -la $Z | grep Reel10; echo FERTIG
