#!/usr/bin/env bash
# Downloads the Baseball Savant leaderboards used here (not redistributed in this repo).
set -euo pipefail
cd "$(dirname "$0")/.."; mkdir -p data && cd data
for y in 2024 2025 2026; do
  curl -sS -g -o "timing_$y.csv" "https://baseballsavant.mlb.com/leaderboard/bat-tracking/swing-timing-miss-distance?type=batter&season[]=$y&split[]=api_pitch_type_group09&csv=true"
  curl -sS -o "ars_$y.csv" "https://baseballsavant.mlb.com/leaderboard/pitch-arsenal-stats?type=batter&pitchType=&year=$y&team=&min=10&csv=true"
  echo "$y done"
done
