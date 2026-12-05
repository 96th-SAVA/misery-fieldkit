# MISERY Fieldkit

Unofficial, community-made modifications for the survival game **MISERY**, plus a few of the scripts used to build them.

**This is a fan project.** It is not made, endorsed, or supported by the game's developers or publisher. Nothing here is official.

> **Where are the mods?**
> Not in this repository — they are published under [**Releases**](../../releases). This repository holds the documentation and a small part of the tooling.

---

## What a mod here actually is

Every modification is a set of three small **patch files**:

```
SomeName_P.pak
SomeName_P.utoc
SomeName_P.ucas
```

You put them in the game's own `Content\Paks` folder. At startup the game finds them by itself and loads them on top of its original data. That is a standard, built-in mechanism of the engine the game runs on — not a trick.

What this means in practice:

| | |
| --- | --- |
| **Nothing is injected** into the running game | No background program, no DLL loaded into the game process, no memory editing |
| **Nothing of the game is replaced** | Original game files stay untouched. The patch files sit *next to* them |
| **Removal is deleting files** | Delete the three files and the game is exactly as it was |
| **No network, no accounts** | The mods do not connect anywhere and collect nothing |
| **Your saves are not rewritten** | Mods change what the game loads, not what it has already written to your save |

---

## Installing

Two ways. Both need the game **fully closed** first — while it is running its data files are locked and a half-finished copy will break the game.

**1. With the installer (recommended)**

Download the installer from [Releases](../../releases) and run it. It finds your game folder on its own, shows every available part with a checkbox, and installs only what you tick. Running it again shows what is already installed, and it can remove the parts you select.

**2. By hand**

Download the archive from [Releases](../../releases), unpack it, and copy the three files of the part you want into:

```
<your Steam library>\steamapps\common\MISERY\MISERY\Content\Paks
```

Put them directly in `Content\Paks` — not into a subfolder.

**Uninstalling:** delete those files, or use the installer's removal option. Nothing else is left behind — no registry entries, no settings, no services.

---

## Things you should know before installing

- **The installer is not code-signed.** Windows SmartScreen will likely warn you about an unknown publisher. That warning is expected for any small unsigned program. Every release lists SHA-256 checksums so you can verify a download matches what was published. If you would rather not run an unknown executable at all, use the manual method — it is just copying files.
- **A game update can break a mod.** Patch files are built against a specific version of the game. After the game updates, a mod built for the old version may stop working or make the game misbehave. If anything looks wrong after an update, remove the mod files first and check whether the problem goes away.
- **Some parts cannot be combined.** Two modifications that change the same piece of the game cannot be installed together. The installer knows these pairs and will not let you tick both.
- **Co-op is not fully tested.** If a modification changes something the whole session shares, every player needs the same version of it. Assume a mismatch can cause problems and treat co-op as experimental.
- **Start with one.** If you install several at once and something breaks, you will not know which one did it.

---

## What is in this repository

```
README.md      this file
tools/         a small part of the scripts used while making the mods
```

The tools are published because people keep asking *how* this kind of thing is made, not because you need them to use the mods. You do **not** need any of them to install anything. See [tools/README.md](tools/README.md).

This is deliberately a small selection, not the full workshop.

---

## Legal and honest

- You need your own legitimate copy of the game. These files are useless without it.
- The patch files contain parts of the game's own content in modified form — that is unavoidable for this kind of modification. They are published for use with a legitimate copy of the game and for no other purpose.
- **No complete game files are distributed here, and no decryption keys of any kind.** You cannot play, extract, or rebuild the game from anything in this repository or its releases.
- The game, its name, and its assets belong to their respective owners. This project claims no rights to them.
- The scripts under `tools/` are the author's own work and are published under the MIT license — see [tools/LICENSE](tools/LICENSE).
- If a rights holder objects to anything published here, open an issue and it will be taken down.

---

## Support

Use [Issues](../../issues) for problems and questions. Useful things to include: what you installed, how you installed it, and what the game did instead of what you expected.

There is no warranty of any kind. You install these at your own risk.
