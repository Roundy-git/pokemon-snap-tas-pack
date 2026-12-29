# Pokemon Snap 64 TAS pack

From Roundy, 29 December 2026. Free for anyone in the community to use.

This pack holds what two Claude projects learned while making Pokemon Snap high score TASes: how scoring works, how the game behaves, the search tools, and 43 finished TAS files. Load it into your own Claude and it can carry on from there.

## If you only want the TASes

You need Python, nothing else. Press the green **Code** button, then **Download ZIP**. Unzip it, open a terminal in that folder and run `python3 tases/make_bk2.py my_tases` (on Windows, `python` in place of `python3`). It writes one BK2 for each run into `my_tases`. Play them in BizHawk 2.10 with the US ROM.

## If you want to make TASes with Claude

1. Start a new project in Claude, one where Claude can run code.
2. Press the green **Code** button here, then **Download ZIP**. Attach that zip and **your own Pokemon Snap (USA) ROM** to your first message. The ROM is not in the pack.
3. Paste this message:

> Unzip the attached pack and put what is inside its top folder straight into /mnt/project-files, so that /mnt/project-files/GUIDE.md exists. Read GUIDE.md. Save memory/MEMORY.md to this project's memory. Then run install.sh and tell me if the test photo scores 4510. Don't start on a Pokemon until I pick one.

Setup takes a few minutes and downloads BizHawk 2.10 from GitHub. After that, name a Pokemon and send its best video or BK2.

The right ROM has this sha1: `edc7c49cc568c045fe48be0d18011c30f393cbaf`

## What runs where

- With Claude, `install.sh` runs on Claude's own cloud computer, not on your PC. It installs what BizHawk needs, downloads BizHawk 2.10 from its GitHub page and checks the download.
- If you only want the TASes, `tases/make_bk2.py` is the only thing you run. It is 15 lines you can read first.
- These files are not readable text: the save states (`*.State`, `*.bk2`, `icy_start.Core.bin`), the course data in `snapsim/courses/`, the shapes archive, a few saved photo records, and the two parts of the faster BizHawk in `bizhawk/fast/` (`patch_core.py` there shows what was changed).

## What is inside

| File or folder | What it is |
|---|---|
| `GUIDE.md` | The main file. Scoring, method, game mechanics, tools, results and open ideas |
| `memory/MEMORY.md` | The short version, ready to save as project memory |
| `pokemon/` | One folder per Pokemon: strategy, limits, dead ends, pictures and the research scripts |
| `tases/` | Inputs of the finished TASes. `make_bk2.py` turns them into BizHawk 2.10 files |
| `bizhawk/` | Runs BizHawk without a screen, a faster copy for searching, and a photo scorer that uses the game's own code |
| `snapsim/` | Simulator for the cart, throws and photo score on six courses |
| `snapsim-shapes.tar.xz` | Over 8,000 saved Pokemon shapes for the simulator |
| `snap-throws/` | Tool for the "lag" apple glitch on demand |
| `snap-tools/` | Older scripts, for reference only |
| `install.sh` | Unpacks the shapes, sets everything up and tests it |

## What is not inside

- **The ROM.** Use your own copy.
- **Videos and work save states.** They are too big. The BK2 files show every finished run.
- **Setups for people playing by hand.** Only the ones for Rapidash and Dugtrio, and a few odds tables, are here.

## Credit

- The BK2 files start from the save state in `NewSnorlax4060.bk2` by **CoolHandMike and KM**.
- Slowbro 4970, Poliwag 5930, Starmie 5110 and Jigglypuff 6590 start from **Icy's** save state and build on Icy's runs. Icy is named as an author in those files.
- Arcanine 6200 uses Icy's inputs for its first 3,803 frames, and names Icy as an author.
- Many of the best ideas in these notes came from Roundy and Icy.
- The game code notes rely on the decompilation at github.com/ethteck/pokemonsnap.
