cd "$(dirname "$0")"; . ./env.sh; until grep -q ENDE fertig12.log 2>/dev/null; do sleep 2; done
Z=/home/user/polnische-baustelle
$PY final12.py fin12 1B 2B 3A 4A 5A && (cd fin12 && $PY ../music.py) && CRF=20 $CPY comp12.py fin12 fin12/v.mp4 fin12/cover.jpg && ffmpeg -v error -y -i fin12/v.mp4 -c:v libx264 -preset faster -crf 25 -maxrate 3800k -bufsize 7600k -threads 4 -pix_fmt yuv420p -c:a copy -metadata title="Dieses Jahr noch fertig" -metadata comment="KI-generiert" -movflags +faststart $Z/Reel09_Dieses-Jahr-noch-fertig.mp4
ls -la $Z | grep Reel09; echo FERTIG
