# Mods

Each mod is small and does one thing. You can install one, several, or all of them, and remove any of them at any time.

**[Download the latest release →](../../../releases?q=mods)**

---

## What each one does

### Flashlight fix

A weapon with a flashlight attachment kept shining after you put it down — the light stayed on in the world as if someone were still holding it. Now a placed weapon's light is off. Turning the flashlight on and off in your hands works exactly as before.

### Stacked builds survive

Taking down a build part no longer destroys what was sitting on top of it. Previously, picking up a chest, wall, floor, sink or router also deleted everything stacked above — with the contents. Now the lower part is removed and whatever stood on it stays where it was, still holding its items.

*Also includes the crafting fix below.*

### Crafting output drops instead of vanishing

When a crafting station has no room for the item it just made, the item is dropped nearby. Before, it was sometimes dropped into a spot that was already occupied and quietly disappeared. The mod tries several spots at increasing distance until one works.

*Already included in "Stacked builds survive" — install this one only if you do not want the build-part change.*

### Status circles

A reworked status display: six round indicators instead of the default set, each with its own percentage, and hunger and thirst shown alongside the rest. Rings stay round instead of stretching into ovals, and the icons keep their normal size.

*Also hides the gas mask frame overlay, below.*

### No gas mask frame

Removes the gas mask frame drawn over the screen while a mask is equipped. The mask still works — only the overlay is hidden.

*Already included in "Status circles" — install this one only if you want nothing else changed about the interface.*

### Cleaner emission screen

The screen shown between emissions is stripped down: no loading ring, no "Loading", no filler text — just the title, in a larger font. The sounds and the timing are untouched, so the pause itself feels the same.

### No camera shake when hit

Taking a hit no longer shakes your camera. The shake when you land from a fall and the shake from your own melee swing are both left alone, so only being hit is affected.

### Unique world tiles

The world is built from prefabricated tiles on a grid. By default the game draws them with replacement, so the same tile can appear several times in one world, and part of the tile pool only unlocks after a number of emissions. With this mod the full pool is available from your very first world, and each tile is used at most once per world — no repeated cells next to each other.

---

## Installing

Two ways. Both need the game **fully closed** first — while it is running, its data files are locked, and a half-finished copy leaves you with a broken installation.

**With the installer (recommended).** Run the `.exe` from the release. It finds your game folder on its own, lists every mod with a checkbox, and installs only what you tick. Run it again later to see what is already installed, or to remove what you no longer want.

**By hand.** Each mod is a folder with three files:

```
SomeName_P.pak
SomeName_P.utoc
SomeName_P.ucas
```

Copy the three files of the mod you want into:

```
<your Steam library>\steamapps\common\MISERY\MISERY\Content\Paks
```

Directly into `Content\Paks`, not into a subfolder. The game finds them at startup by itself.

## Uninstalling

Delete the files you copied, or use the installer's removal option. Nothing else is left behind — no registry entries, no settings, no background services. The game is exactly as it was.

---

## Good to know

**These two pairs cannot be combined**, because each pair changes the same part of the game. The installer knows about them and will not let you tick both:

| | |
| --- | --- |
| *Stacked builds survive* | ✗ *Crafting output drops* — already inside the first one |
| *Status circles* | ✗ *No gas mask frame* — already inside the first one |

**Co-op is not fully tested.** Treat it as experimental. Based on what each mod changes:

| Mod | In co-op |
| --- | --- |
| Stacked builds, crafting output, flashlight | needed by **every** player — install on the host first |
| Status circles, gas mask frame, emission screen, camera shake | affect only your own screen |
| Unique world tiles | needed by **every** player, in the **same version** — the world is generated on each machine separately |

**A game update can break any of this.** These files are built against a specific version of the game. If the game misbehaves after an update, remove the mod files first and check whether the problem goes away.

**Install one at a time** the first time around. If you add several at once and something looks wrong, you will not know which one did it.

**Nothing here touches your saves.** Mods change what the game loads, not what it has already written. The generated world is not stored in your save either.
