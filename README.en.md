# FUJIFILM GFX100S · R34 SD Card Extension

[简体中文](README.md) · **English** · [Download the build tools from GitHub](https://github.com/xlxsui/gfx100s-firmware/archive/refs/heads/main.zip)

For the **GFX100S running firmware 2.13**. Use an exFAT SD card to start the camera with Open Gate recording, three digital crop settings, AF5 face and eye detection, and two additional film simulations. Power on normally to return to the factory system.

**R34 is an integrated test build.** This project provides scripts and a patch. Supply your own original 2.13 DAT file to generate the two SD boot files locally. The older [v34](docs/v34.md) refers to an earlier face detection build.

## Features

| Feature | How to use it |
|---|---|
| Open Gate 4:3 | Select OG under Movie Setting → Movie Mode. Choose 29.97p or 23.98p at 3840×2880, or 59.94p or 50p at 3200×2400. |
| High frame rate 4K | Select 59.94p or 50p at 3840×2160. R34 changes when the camera takes the next autofocus measurement during recording. |
| Digital crop | Assign **Preview Depth of Field** to an Fn button. In stills mode, press it to cycle through full frame, 60 MP, 40 MP and 24 MP. The EVF and LCD show framing guides. JPEGs and the immediate image preview follow the crop. RAF files retain the full field of view. |
| AF5 RC4 | Turn on Face/Eye Detection in the camera menu. Auto, left-eye and right-eye priority remain available. AF5 searches around the last known position to help recover a lost target. |
| Film simulations | Choose REALA ACE or FORTE CHROME under Image Quality Setting → Film Simulation or in the Q menu. FORTE CHROME uses a color profile fitted by this project. |

## Build the SD files

1. Download and extract the [source archive](https://github.com/xlxsui/gfx100s-firmware/archive/refs/heads/main.zip). Install [Python 3.11 or later](https://www.python.org/downloads/).
2. Download the original **2.13** firmware from [Fujifilm’s GFX100S download page](https://www.fujifilm-x.com/global/support/download/firmware/cameras/gfx100s/). Place the file at `inputs/GXUP0004.DAT` in the extracted project.
3. Open a terminal in the project root and run the command for your system. The build runs locally using only the Python standard library.

| System | Command |
|---|---|
| Windows | `python scripts/build_r34.py` |
| macOS / Linux | `python3 scripts/build_r34.py` |

Back up your card first. From **`sd/r34/`**, copy **both** `FFINIT.BIN` and `FFBOOT.BIN` from the same build to the root of an **exFAT** SD card. Keep the original DAT on your computer.

## Start and exit

Insert the card while the camera is off. **Press the rear command dial inward, hold AF-ON at the same time and switch the camera on.** Release both buttons when the display comes on. Look for OG in Movie Mode or REALA ACE and FORTE CHROME in Film Simulation.

Repeat this combination each time you want to load the extension. To return to the factory system, wait for card activity to finish, switch off, then power on normally.

## Known issues

- **High frame rate Open Gate AF** can stay out of focus after a subject change at 59.94p. Testing at 50p with more lenses is ongoing. Record a short test and check focus at high magnification before an important take. Use manual focus if needed.
- **Digital crop** shares the framing grid settings. An existing grid selection may activate a crop. Check the guides before shooting. The MP figures describe approximate crop areas. JPEG dimensions depend on image quality settings.
- **Startup and menus** can vary with the card and lens. Use exFAT only. For jumping or frozen menus, see [SD card setup and recovery (Chinese)](docs/SD卡准备.md).

When [reporting an issue](https://github.com/xlxsui/gfx100s-firmware/issues), include R34, the lens, card, resolution, frame rate, AF settings, steps to reproduce and the corresponding `AF*.LOG`.

## Disclaimer and license

**Locally generated SD boot files are for research only. Please delete `FFINIT.BIN` and `FFBOOT.BIN` from your computer and SD card within 24 hours of generating them.**

This is an independent community experiment. Back up your photos and camera settings and test with a spare card. You assume the risks of device malfunction, settings changes and data loss. See the [GPL](LICENSE), including sections 11 and 12 on warranty and liability, for the terms covering the project code.

## Research and credits

Technical notes in Chinese cover the [R34 build and recording tests](docs/R34.md), [AF5 comparisons](docs/AF5-RC1.md), [digital crop](docs/数码裁切与V1.8人眼优化.md), [changes](CHANGELOG.md) and [upstream licenses](UPSTREAM.md).

Thanks to [DearShokaku](https://github.com/xlxsui/gfx100s-firmware/pull/1) for video readout and buffer research, [YuYue1208](https://github.com/YuYue1208/gfx-cinema-firmware) for the initial Open Gate implementation, [joker08267](https://github.com/xlxsui/gfx100s-firmware/pull/5) for digital crop and R2 Lite, [irves3h](https://github.com/xlxsui/fuji-xp4-face/pull/2) for grid search, [FujiMod](https://github.com/justjake/fujimod) for the SD loader and [moeKiwiSAMA](https://github.com/moeKiwiSAMA/gfx100s-emulator) for the emulator.
