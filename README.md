# Reel-Werkstatt

Werkzeuge für kurze Comedy-Reels (9:16) im Konsolenspiel-Look. Das Thema ist austauschbar.

## Ablauf pro Video
1. Drehbuch mit 2 bis 3 Varianten pro Szene
2. Szenenwahl-Seite: Clips ansehen, auswählen, Code schicken
3. Hörproben der Stimmen, Freigabe abwarten
4. Nur die gewählten Szenen fertig rendern

## Regeln für den Stil
- Rund 30 Sekunden, Schnitt etwa alle 1,5 Sekunden (über 60 Sekunden, wenn es für die TikTok-Vergütung zählen soll)
- „pov: …“ oben am Anfang, Sätze mit 2 bis 6 Wörtern, trockener Schluss
- Eigene Figuren: keine Gesichter, Namen oder Sprüche fremder Kanäle, keine echten Personen
- Frauen grundsätzlich etwas kleiner als Männer (`frau=True` in `film/anim.py`)
- Marek spricht nur Deutsch mit polnischem Akzent, einziges polnisches Wort ist „kurwa“
- Als KI-Inhalt kennzeichnen

## Ordner
- `spiellook/`: Blender-Figuren und Kulisse (`game.py`), Texturen (`tex.py`), Gesichtspunkte (`lm.py`), Untertitel (`cap.py`)
- `film/`: Schnittplan, Animation, Musik und Zusammensetzen
- `figuren/`: freigegebene Gesichter mit Gesichtspunkten
- `szenenwahl/`: Vorschau-Clips, Musik und Auswahlseite
- `stimmen/`: Sprachausgabe und Prüfung
- `restzeit/`: Seite mit Countdown bis zum fertigen Video
- `gesichter.sh`: erfundene Fotogesichter erzeugen

## Quellen
- Gesichter: Z-Image-Turbo und Qwen3-4B (Apache-2.0) über stable-diffusion.cpp
- Stimmen: Chatterbox Multilingual, Vorlage Thorsten-Voice (CC0)
- Texturen: Poly Haven (CC0)

Stand: erste Fassung. Die Skripte sind noch auf „Polnische Baustelle“ zugeschnitten und enthalten feste Pfade. Der Umbau auf austauschbare Themen folgt.
