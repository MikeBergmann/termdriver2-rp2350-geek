# TermDriver2 for the Waveshare [RP2350-GEEK](https://www.waveshare.com/wiki/RP2350-GEEK)

[![CI](https://github.com/MikeBergmann/termdriver2-rp2350-geek/actions/workflows/ci.yml/badge.svg)](https://github.com/MikeBergmann/termdriver2-rp2350-geek/actions/workflows/ci.yml)

Unofficial port of [jamesbowman/termdriver2](https://github.com/jamesbowman/termdriver2) (USB-serial terminal with a 240x240 display) to the [Waveshare RP2350-GEEK](https://www.waveshare.com/wiki/RP2350-GEEK) (240x135 display). This port is not endorsed by the original author. This repo holds only the changes: upstream is a submodule pinned to a fixed version, and `patches/` is applied on top at build time.

## Layout

| Path | Purpose |
|---|---|
| `upstream/` | upstream submodule. |
| `patches/` | GEEK changes (e.g. pins, geometry, etc.). |
| `art/mkpinout.py` | Generates the GEEK pinout splash image during the build. |
| `distrobox.ini`, `setup.sh` | Build environment (container, Pico SDK, etc.). |
| `build.sh` | Exports upstream into `work/`, applies patches, builds and writes `dist/td2.uf2`. |

## Build

```sh
git clone --recurse-submodules <this repo>
distrobox-assemble create --file distrobox.ini
distrobox enter termdriver2 -- ./setup.sh    # once: Pico SDK 2.1.1 + picotool
distrobox enter termdriver2 -- ./build.sh    # -> dist/td2.uf2
```

CI (`.github/workflows/ci.yml`) runs the same scripts on every push and pull request and uploads `td2.uf2` as an artifact. Tags `v*` also publish it as a GitHub release.

## Flash

Enter BOOTSEL (the `RP2350` USB drive), then copy `dist/td2.uf2` to it. 

Either:

1. **BOOT button:** hold BOOT while plugging in the GEEK.
2. **Short escape sequence** (no ID check, verified on a real GEEK):
   
   ```sh
   printf '\033[79218;0l' > /dev/ttyACM0
   ```
3. **Upstream script** (queries the board ID, then sends the ID-locked; needs `pyserial`):
   
   ```sh
   python3 upstream/demos/reset_to_uf2.py /dev/ttyACM0
   ```

Methods 2 and 3 are echoed to the UART TX pin, so unplug any target first.

## Wiring

3.3 V logic only.

| Header | Pin | Signal |
|---|---|---|
| H3 (UART) | 1 / 2 / 3 | TX GP4 / GND / RX GP5 |
| H1 (I2C) | 1 / 2 / 3 / 4 | GND / 3V3 out / DTR GP28 / RTS GP29 |

DTR and RTS are on ADC pins: outputs only, never feed them 5 V.

## Display

1.14" 240x135 landscape. The 40 px status bar leaves 10 text rows.

## Limitation

The GEEK has no standalone mode: H1 pin 2 is a 3V3 output only. The schematic ties VBUS straight to the RT9193 input with no diode, and the datasheet gives no back-drive rating, so the board always needs USB power. If you want to use it standalone-like usa a powerbank. 

## Not done yet

- Hardware checks: DTR/RTS on H1.
- SPI runs at 37.5 MHz (RP2350 default clock); raising `clk_sys` restores 62.5 MHz.
- Direction arrows are missing from the splash pinout guide.

## License

BSD 3-Clause, see `LICENSE`. Original firmware copyright (c) 2025 James Bowman; the GEEK patches are by Mike Bergmann under the same licence.
