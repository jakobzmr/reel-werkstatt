#!/bin/bash
# gesichter.sh NAME SEED "Beschreibung"  -> NAME.png (erfundene Person, frontal). Braucht stable-diffusion.cpp (SD) und die Modelle in $M
SD=${SD:-sd-cli}; M=${M:-modelle}
"$SD" --diffusion-model $M/zi.gguf --llm $M/q3.gguf --vae $M/ae.safetensors --cfg-scale 1 --steps 8 -W 512 -H 512 -t 4 --diffusion-fa -s "$2" -o "$1.png" -p "ID photo, looking straight into the camera, perfectly frontal symmetrical head, neutral expression, mouth closed, both ears visible, whole head with space above, even flat soft light, plain light grey background, photorealistic, 2000s digital camera. $3"
