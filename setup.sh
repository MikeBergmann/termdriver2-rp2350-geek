#!/bin/sh
# One-time setup, run inside the distrobox: distrobox enter termdriver2 -- ./setup.sh
set -e
SDK=$HOME/pico-sdk
[ -d $SDK/lib/tinyusb/src ] || {
  rm -rf $SDK
  git clone --depth 1 --recurse-submodules --shallow-submodules -b 2.1.1 https://github.com/raspberrypi/pico-sdk $SDK
}
[ -x $HOME/.local/bin/picotool ] || {
  T=$(mktemp -d)
  git clone --depth 1 https://github.com/raspberrypi/picotool $T/picotool
  cmake -S $T/picotool -B $T/b -DPICO_SDK_PATH=$SDK -DCMAKE_INSTALL_PREFIX=$HOME/.local
  cmake --build $T/b -j8
  cmake --install $T/b
  rm -rf $T
}
