#!/usr/bin/env bash
# Builds the OpenFace 2.2 FeatureExtraction binary used by the MER/AffectGPT preprocessing (MERTools
# feature_extraction/visual/extract_openface.py, process_type 'videoOne': FeatureExtraction -f <video> -out_dir <dir>),
# with the CE-CLM patch experts from the OpenFace download script. Idempotent; prints the binary path on the last line.
# Usage: bash v29_openface_setup.sh [ROOT=/tmp/openface]      (FORCE_DLIB_SRC=1 builds dlib 19.24 from source)
set -euo pipefail
ROOT=${1:-/tmp/openface}
OF_COMMIT=3d4b5cf8d96138be42bed229447f36cbb09a5a29
BIN=$ROOT/OpenFace/build/bin/FeatureExtraction
PE=$ROOT/OpenFace/build/bin/model/patch_experts
if [ -x "$BIN" ] && [ -f "$PE/cen_patches_1.00_of.dat" ]; then echo "$BIN"; exit 0; fi
mkdir -p "$ROOT"; cd "$ROOT"
export DEBIAN_FRONTEND=noninteractive
SUDO=""; [ "$(id -u)" != 0 ] && SUDO=sudo
$SUDO apt-get update -q >/dev/null 2>&1 || true
$SUDO apt-get install -y -q build-essential cmake git curl libopenblas-dev liblapack-dev libopencv-dev \
     libboost-filesystem-dev libboost-system-dev >/dev/null

# dlib >= 19.13 (OpenFace CMakeLists); the distribution package when recent enough, else 19.24 from source
DLIB_ARGS=""
if [ -z "${FORCE_DLIB_SRC:-}" ] && $SUDO apt-get install -y -q libdlib-dev >/dev/null 2>&1 \
   && dpkg --compare-versions "$(dpkg-query -W -f='${Version}' libdlib-dev)" ge 19.13; then
  echo "dlib: system $(dpkg-query -W -f='${Version}' libdlib-dev)" >&2
else
  if [ ! -d "$ROOT/dlib-install" ]; then
    rm -rf dlib-19.24; git clone -q --depth 1 -b v19.24 https://github.com/davisking/dlib.git dlib-19.24
    mkdir -p dlib-19.24/build && cd dlib-19.24/build
    cmake -D CMAKE_BUILD_TYPE=Release -D CMAKE_INSTALL_PREFIX="$ROOT/dlib-install" -D BUILD_SHARED_LIBS=OFF \
          -D CMAKE_POSITION_INDEPENDENT_CODE=ON .. >/dev/null
    make -j"$(nproc)" install >/dev/null; cd "$ROOT"
  fi
  DLIB_ARGS="-Ddlib_DIR=$ROOT/dlib-install/lib/cmake/dlib"
  echo "dlib: built from source (19.24)" >&2
fi

# OpenFace at a fixed commit (the last commit of the public repository)
if [ ! -d OpenFace/.git ]; then
  rm -rf OpenFace; git init -q OpenFace; cd OpenFace
  git remote add origin https://github.com/TadasBaltrusaitis/OpenFace.git
  git fetch -q --depth 1 origin "$OF_COMMIT"; git checkout -q FETCH_HEAD; cd "$ROOT"
fi
# CE-CLM patch experts (download_models.sh of the repository); sha256 recorded on 2026-12-17
M=$ROOT/OpenFace/lib/local/LandmarkDetector/model/patch_experts
while read -r sum url name; do
  if [ ! -f "$M/$name" ] || ! echo "$sum  $M/$name" | sha256sum -c --status; then
    curl -sSL --retry 3 -o "$M/$name" "$url"
  fi
  echo "$sum  $M/$name" | sha256sum -c --status || { echo "checksum mismatch: $name" >&2; exit 1; }
done <<'EOF'
99d3df9888115428075de7b8f1bc86176881de640c2fdf47e2ab0cee556661bf https://www.dropbox.com/s/7na5qsjzz8yfoer/cen_patches_0.25_of.dat?dl=1 cen_patches_0.25_of.dat
1070bff51b077ee6a18ce8e1ebbc6f568e1a7a469f6911a8263413878b3df469 https://www.dropbox.com/s/k7bj804cyiu474t/cen_patches_0.35_of.dat?dl=1 cen_patches_0.35_of.dat
3f08124067e326e83e3261a55c79493e745b01138c9c1b59713dd9b17424168e https://www.dropbox.com/s/ixt4vkbmxgab1iu/cen_patches_0.50_of.dat?dl=1 cen_patches_0.50_of.dat
bed961bbfa2cc41a709d44c1d1d8a92b2537bc46f2fd6ab430c137fedd0e21b0 https://www.dropbox.com/s/2t5t1sdpshzfhpj/cen_patches_1.00_of.dat?dl=1 cen_patches_1.00_of.dat
EOF
mkdir -p OpenFace/build && cd OpenFace/build
cmake -D CMAKE_BUILD_TYPE=RELEASE $DLIB_ARGS .. >/dev/null
make -j"$(nproc)" FeatureExtraction >/dev/null
[ -f "$PE/cen_patches_1.00_of.dat" ] || cp "$M"/cen_patches_*.dat "$PE"/
echo "$BIN"
