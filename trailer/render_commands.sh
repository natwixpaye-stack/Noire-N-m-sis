#!/usr/bin/env bash
# À lancer APRÈS captures melonDS réelles (fichiers dans trailer/captures/*.mp4). Aucun rendu inventé.
set -euo pipefail
ffmpeg -i trailer/concat_main.mp4 -vf "scale=1920:1080:flags=lanczos,fps=30" -c:v libx264 -crf 17 -pix_fmt yuv420p trailer/emesis_trailer_en_85s.mp4
ffmpeg -ss 0 -t 25 -i trailer/emesis_trailer_en_85s.mp4 -c copy trailer/emesis_trailer_en_short_25s.mp4
ffmpeg -i trailer/emesis_trailer_en_85s.mp4 -vf "crop=608:1080:(in_w-608)/2:0,scale=1080:1920" -c:v libx264 -crf 17 -pix_fmt yuv420p trailer/emesis_trailer_en_vertical_9x16.mp4
