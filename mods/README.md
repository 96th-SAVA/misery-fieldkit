# Mods

**English** · [Русский](README.ru.md)

Each mod is small and does one thing. You can install one, several, or all of them, and remove any of them at any time.

**[Download the latest release →](../../../releases?q=mods)** · [How to install](../README.md#install)

---

## What each one does

| Mod | In one line | Details |
| --- | --- | --- |
| [Flashlight](Flashlight/) | A weapon you put down no longer keeps shining | [→](Flashlight/README.md) |
| [PlacedStack](PlacedStack/) | Taking down a build part no longer destroys what stood on it | [→](PlacedStack/README.md) |
| [CraftDrop](CraftDrop/) | Crafted items drop nearby instead of vanishing | [→](CraftDrop/README.md) |
| [StatBars](StatBars/) | Reworked status circles with percentages, hunger and thirst | [→](StatBars/README.md) |
| [NoGasMask](NoGasMask/) | Hides the gas mask frame drawn over the screen | [→](NoGasMask/README.md) |
| [FlashScreen](FlashScreen/) | A clean emission screen, without the loading clutter | [→](FlashScreen/README.md) |
| [NoHitShake](NoHitShake/) | Taking a hit no longer shakes your camera | [→](NoHitShake/README.md) |
| [WorldGenUnique](WorldGenUnique/) | Every world tile is used at most once, full pool from the start | [→](WorldGenUnique/README.md) |

Each folder above holds that mod's three files and its own description in English and Russian. For installing, the [release](../../../releases?q=mods) is easier: it comes with the installer and plain-text instructions.

---

## Installing

Full instructions, including how to find the game folder: **[main README](../README.md#install)**.

The short version: close the game, then either run the installer and tick what you want, or copy a mod's three files into

```
<your Steam library>\steamapps\common\MISERY\MISERY\Content\Paks
```

To uninstall, delete those files or use the installer's removal option.

---

## Good to know

**These two pairs cannot be combined**, because each pair changes the same part of the game. The installer knows about them and will not let you tick both:

| Install this | …and not this |
| --- | --- |
| [PlacedStack](PlacedStack/) | [CraftDrop](CraftDrop/) — already inside PlacedStack |
| [StatBars](StatBars/) | [NoGasMask](NoGasMask/) — already inside StatBars |

**Co-op is not fully tested.** Treat it as experimental. Based on what each mod changes:

| Mod | In co-op |
| --- | --- |
| PlacedStack, CraftDrop, Flashlight | needed by **every** player — install on the host first |
| StatBars, NoGasMask, FlashScreen, NoHitShake | affect only your own screen |
| WorldGenUnique | needed by **every** player, in the **same version** — the world is generated on each machine separately |

**A game update can break any of this.** These files are built against a specific version of the game. If the game misbehaves after an update, remove the mod files first and check whether the problem goes away.

**Install one at a time** the first time around. If you add several at once and something looks wrong, you will not know which one did it.

**Nothing here touches your saves.** Mods change what the game loads, not what it has already written. The generated world is not stored in your save either.

---

By **96th_sava** · [CC BY-NC 4.0](LICENSE) — credit the author, no commercial use. Modified versions are fine if the credit stays.
