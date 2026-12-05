# Tools

Part of [MISERY Fieldkit](../README.md). Looking for the mods themselves? → [mods/](../mods/README.md)

**[Download the latest release →](../../../releases?q=tools)** (or just copy the files from this folder — they are plain scripts)

A small part of the scripts used while making the mods. **You do not need any of this to install or play.** It is here for people curious about how the work is done.

This is a selection, not the whole toolchain. There is no build pipeline here and no game data of any kind.

## What each one does

| File | What it is for |
| --- | --- |
| `disasm.py` | Prints a blueprint function's compiled bytecode as readable lines. Input is a JSON dump of a game asset produced by [UAssetAPI / UAssetGUI](https://github.com/atenfyr/UAssetGUI). Without this, that bytecode is a wall of nested JSON. |
| `check-world.py` | Reads the game's log after an in-game level dump and prints the world's tile grid as a table, plus which tiles repeat. Used to check procedural generation from the outside instead of guessing. |
| `run-dev.bat` | Starts the game's own logging build with a live log window and a quieter log filter. |
| `watch-log.ps1` | Follows the log file live, keeps only the interesting lines, colours them, and mirrors them into a plain text file. |

## Requirements

- `disasm.py`, `check-world.py` — Python 3.9 or newer. No packages to install.
- `run-dev.bat`, `watch-log.ps1` — Windows. The PowerShell script needs no special execution policy if you run it as `powershell -File watch-log.ps1`.

## Paths

`run-dev.bat` and `watch-log.ps1` have a path at the top pointing at a game installation. **Open them and change it to your own path** before use. `check-world.py` takes the log path as an argument.

## Usage

```
python disasm.py <asset.json> <FunctionName>

python check-world.py "<path to>\MISERY\Saved\Logs\MISERY.log"

run-dev.bat

powershell -File watch-log.ps1 -Log "<path to>\MISERY.log" -Feed .\feed.txt
```

For `check-world.py` you first need a dump in the log: open the in-game console with `~` and run `DumpLevelCollections`. The script reads the most recent dump in the file.

## A note on the logging build

`run-dev.bat` does not patch anything and does not inject anything. Some games ship more than one build of the executable, and one of them may keep its logging enabled while the one the store launches has logging stripped out at compile time. The script simply starts that other, already-present executable with logging flags. If your copy of the game has no such build, this script has nothing to start — that is normal, and nothing in the mods depends on it.

MIT licensed — see [LICENSE](LICENSE).
