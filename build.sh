#!/bin/sh
# Build the GEEK firmware: pristine upstream (submodule) + patches/ + art/ -> dist/td2.uf2
# Run inside the distrobox: distrobox enter termdriver2 -- ./build.sh
set -e
export PATH=$HOME/.local/bin:$PATH
rm -rf work && mkdir work
git -C upstream archive HEAD | tar -x -C work
for p in patches/*.patch; do git apply --directory=work "$p"; done
python3 art/mkpinout.py work/marketing/pinout.png  # newer than the extracted file, so make regenerates gen/*.i
make -C work PICO_BOARD=pico2 PYTHON=python3 >work/build.log 2>&1 || { tail -30 work/build.log; exit 1; }
mkdir -p dist && cp work/firmware/build/td2.uf2 dist/
echo built dist/td2.uf2
