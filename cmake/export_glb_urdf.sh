#!/bin/bash
# Copyright 2026 Agilex Robotics
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# Generate *_glb.urdf and GLB meshes into the build tree.
# Arguments: src_urdf out_dir converter_dir run_dir git_repo git_tag stamp python
set -euo pipefail

if [[ $# -ne 8 ]]; then
  echo "export_glb_urdf.sh: expected 8 arguments, got $#" >&2
  exit 2
fi

SRC_URDF=$1
OUT=$2
CONVERTER_DIR=$3
RUN_DIR=$4
GIT_REPO=$5
GIT_TAG=$6
STAMP=$7
PYTHON=$8
CLONE_DIR="$(dirname "$RUN_DIR")/convert_meshes_to_glb_repo"
SOURCE=""

if [[ -n "$CONVERTER_DIR" ]]; then
  if [[ ! -f "$CONVERTER_DIR/convert_meshes_to_glb.py" || ! -f "$CONVERTER_DIR/convert_meshes_to_glb.cpp" ]]; then
    echo "converter directory is missing convert_meshes_to_glb.py or convert_meshes_to_glb.cpp: $CONVERTER_DIR" >&2
    exit 1
  fi
  SOURCE=$CONVERTER_DIR
else
  marker="$CLONE_DIR/.lookie_clone_source"
  want="${GIT_REPO} ${GIT_TAG}"
  if [[ ! -f "$CLONE_DIR/convert_meshes_to_glb.py" || ! -f "$marker" || "$(cat "$marker")" != "$want" ]]; then
    rm -rf "$CLONE_DIR"
    GIT_TERMINAL_PROMPT=0 git clone --depth 1 --branch "$GIT_TAG" "$GIT_REPO" "$CLONE_DIR"
    printf '%s\n' "$want" > "$marker"
  fi
  SOURCE=$CLONE_DIR
fi

tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT
{
  if [[ -n "$CONVERTER_DIR" ]]; then
    printf 'dir=%s\n' "$CONVERTER_DIR"
  else
    printf 'repo=%s\ntag=%s\n' "$GIT_REPO" "$GIT_TAG"
  fi
  sha256sum "$SOURCE/convert_meshes_to_glb.py" "$SOURCE/convert_meshes_to_glb.cpp"
  find "$SRC_URDF" -type f -printf '%s %T@ %p\n' | LC_ALL=C sort
} > "$tmp"

if [[ -f "$STAMP" && -d "$OUT" ]] && cmp -s "$tmp" "$STAMP" \
    && find "$OUT" -name '*_glb.urdf' -print -quit | grep -q .
then
  echo "GLB urdf is up to date: $OUT"
  exit 0
fi

rm -rf "$OUT" "$RUN_DIR"
mkdir -p "$RUN_DIR"
cp "$SOURCE/convert_meshes_to_glb.py" "$SOURCE/convert_meshes_to_glb.cpp" "$RUN_DIR/"
"$PYTHON" "$RUN_DIR/convert_meshes_to_glb.py" \
  --src "$SRC_URDF" \
  --dst "$OUT" \
  --urdf-suffix _glb \
  --ignore-suffix _glb
mv "$tmp" "$STAMP"
trap - EXIT
