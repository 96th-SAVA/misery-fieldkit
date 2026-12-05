"""Print the generated world as a grid of tiles, read from the game's log.

The world is assembled from prefabricated tiles placed on a grid. The game can
dump the levels it currently has loaded, and each loaded tile appears in the log
with its grid coordinates -- so the whole layout can be checked from outside the
game instead of walking around and guessing.

How to get a dump:
    1. start the game (a build that writes a log)
    2. open the in-game console with `~`
    3. run: DumpLevelCollections

Then:
    python check-world.py "<path to>\\MISERY\\Saved\\Logs\\MISERY.log"

The most recent dump in the file is the one used. Output is the tile grid, how
many distinct tiles it used, and which tiles repeat.
"""
import collections
import pathlib
import re
import sys

if len(sys.argv) < 2:
    sys.exit(__doc__)

log = pathlib.Path(sys.argv[1])
if not log.exists():
    sys.exit(f"no such log file: {log}")

text = log.read_bytes().decode("utf-8", "replace")

dumps = text.split("--- Dumping LevelCollections ---")
if len(dumps) < 2:
    sys.exit("no dump in this log: run DumpLevelCollections in the game console first")
block = dumps[-1]

# .../WorldPresets/[<subfolder>/]<seed>_<x>_<y>.L_<TileName>
pattern = re.compile(
    r"Level /Game/Blueprints/WorldGeneration/WorldPresets/"
    r"(?:[A-Za-z0-9_/]+/)?(\d+)_(\d+)_(\d+)\.(L_[A-Za-z0-9_]+)"
)

cells = {}
seed = None
for s, x, y, tile in pattern.findall(block):
    seed = s
    cells[(int(x), int(y))] = tile

if not cells:
    sys.exit("the dump holds no generated cells (only hand-placed levels?)")

xs = sorted({x for x, _ in cells})
ys = sorted({y for _, y in cells})
width = max(len(t) for t in cells.values()) + 2

print(f"=== seed {seed}: {len(cells)} cells, grid {len(xs)}x{len(ys)} ===\n")
print(" " * 6 + "".join(f"y={y}".ljust(width) for y in ys))
for x in xs:
    print(f"x={x}  " + "".join(cells.get((x, y), "-").ljust(width) for y in ys))

counts = collections.Counter(cells.values())
repeats = {t: n for t, n in counts.items() if n > 1}

print(f"\ndistinct tiles: {len(counts)} of {len(cells)} cells")
print(f"repeated: {repeats if repeats else 'none'}")

# The cell you spawn in plus its four neighbours -- the part of the map a player
# actually sees first, and the most noticeable place for a repeat.
cx, cy = xs[len(xs) // 2], ys[len(ys) // 2]
neighbourhood = {
    p: cells[p]
    for p in [(cx, cy), (cx, cy - 1), (cx, cy + 1), (cx - 1, cy), (cx + 1, cy)]
    if p in cells
}
print(f"centre + neighbours: {[f'{k}={v}' for k, v in neighbourhood.items()]}")
unique = len(set(neighbourhood.values())) == len(neighbourhood)
print(f"all different there: {'yes' if unique else 'NO'}")
