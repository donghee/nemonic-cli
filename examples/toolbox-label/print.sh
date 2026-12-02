#!/usr/bin/env bash
# Render one label per argument and print each via nemonic-cli.
# Usage: ./print.sh "연마줄" ["드라이버" ...]
set -euo pipefail

if [[ $# -eq 0 ]]; then
  echo "usage: $0 TEXT [TEXT ...]" >&2
  exit 2
fi

script_dir="$(cd "$(dirname "$0")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"
cli="${NEMONIC_CLI:-$repo_root/target/release/nemonic-cli}"
serial="${NEMONIC_SERIAL:-}"
pt="${PT:-48}"
height_mm="${HEIGHT_MM:-24}"
font="${FONT:-/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc}"
out_dir="${OUT_DIR:-$script_dir/out}"
mkdir -p "$out_dir"

i=0
for text in "$@"; do
  out="$out_dir/label_$i.png"
  python3 "$script_dir/render.py" "$text" --pt "$pt" --height-mm "$height_mm" --font "$font" -o "$out"

  cmd=("$cli")
  if [[ -n "$serial" ]]; then
    cmd+=(--serial "$serial")
  fi
  cmd+=(print "$out")

  echo "+ ${cmd[*]}"
  "${cmd[@]}"
  i=$((i + 1))
done
