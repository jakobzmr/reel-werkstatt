cd "$(dirname "$0")"; . ./env.sh; until grep -q ENDE fertig14.log 2>/dev/null; do sleep 2; done
Z=/home/user/polnische-baustelle
$PY final14.py fin14 1C 2B 3A 4B 5B && (cd fin14 && $PY ../music14.py) && CRF=20 $CPY comp14.py fin14 fin14/v.mp4 fin14/cover.jpg && ffmpeg -v error -y -i fin14/v.mp4 -c:v libx264 -preset faster -crf 25 -maxrate 3800k -bufsize 7600k -threads 4 -pix_fmt yuv420p -c:a copy -metadata title="Nur kurz zum Baumarkt" -metadata comment="KI-generiert" -movflags +faststart $Z/Reel11_Nur-kurz-zum-Baumarkt.mp4
ls -la $Z | grep Reel11; echo FERTIG
