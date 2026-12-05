# MISERY Fieldkit

Unofficial, community-made modifications for the survival game **MISERY**, and a small part of the tooling used to build them. A fan project — not made, endorsed, or supported by the game's developers.

Неофициальные модификации для игры **MISERY** и небольшая часть инструментов, которыми они собраны. Любительский проект, со студией не связан.

---

## Install

**Close the game completely first.** While it is running, its data files are locked, and a half-finished copy leaves you with a broken installation.

**The easy way.** Download the installer from the [latest `mods-` release](../../releases?q=mods), run it, tick the mods you want. It finds the game folder on its own and can remove mods later just as easily.

**By hand.** Download `misery-fieldkit-mods-…zip` from the same release and unpack it. Inside is one folder per mod, each holding three files. Copy the three files of the mod you want into your game's `Content\Paks` folder:

```
<your Steam library>\steamapps\common\MISERY\MISERY\Content\Paks
```

Directly into `Content\Paks`, not into a subfolder. That is the whole installation — the game finds them at startup.

**Don't know where the game is?** Press <kbd>Win</kbd> + <kbd>R</kbd> and paste this. It checks every drive for the usual Steam layouts and opens the right folder:

```
powershell -c "ii ((gdr -p FileSystem|%{$_.Root+'SteamLibrary';$_.Root+'Program Files (x86)\Steam';$_.Root+'Steam'}|%{$_+'\steamapps\common\MISERY\MISERY\Content\Paks'}|?{Test-Path $_})[0])"
```

If Steam is in its default place, this shorter one is enough:

```
%ProgramFiles(x86)%\Steam\steamapps\common\MISERY\MISERY\Content\Paks
```

*(The Run box has no working directory, so a truly relative path is not possible there — these two are the closest equivalents. If neither opens, use the installer: it locates the folder through Steam itself.)*

**To uninstall:** delete the files you copied, or use the installer's removal option. Nothing else is left behind — no registry entries, no settings, no background services.

→ **[What each mod does](mods/README.md)** · conflicts and co-op notes are there too.

---

## Установка

**Сначала полностью закройте игру.** Пока она запущена, её файлы данных заблокированы, и копирование оборвётся на середине — установка окажется битой.

**Простой способ.** Скачайте установщик из [последнего релиза `mods-`](../../releases?q=mods), запустите и отметьте галочками нужные моды. Папку игры он находит сам, и так же просто умеет удалять моды обратно.

**Вручную.** Скачайте из того же релиза `misery-fieldkit-mods-…zip` и распакуйте. Внутри по папке на каждый мод, в каждой три файла. Скопируйте три файла нужного мода в папку игры `Content\Paks`:

```
<ваша библиотека Steam>\steamapps\common\MISERY\MISERY\Content\Paks
```

Именно в `Content\Paks`, не в подпапку. Это вся установка — игра подхватит их при запуске.

**Не знаете, где лежит игра?** Нажмите <kbd>Win</kbd> + <kbd>R</kbd> и вставьте строку ниже. Она проверит все диски на обычные расположения Steam и откроет нужную папку:

```
powershell -c "ii ((gdr -p FileSystem|%{$_.Root+'SteamLibrary';$_.Root+'Program Files (x86)\Steam';$_.Root+'Steam'}|%{$_+'\steamapps\common\MISERY\MISERY\Content\Paks'}|?{Test-Path $_})[0])"
```

Если Steam стоит на месте по умолчанию, хватит короткой строки:

```
%ProgramFiles(x86)%\Steam\steamapps\common\MISERY\MISERY\Content\Paks
```

*(У окна «Выполнить» нет рабочей папки, поэтому по-настоящему относительный путь там невозможен — это два самых близких варианта. Если ни один не открылся, используйте установщик: он находит папку через сам Steam.)*

**Чтобы удалить:** удалите скопированные файлы или воспользуйтесь удалением в установщике. Больше ничего не остаётся — ни записей в реестре, ни настроек, ни служб.

→ **[Что делает каждый мод](mods/README.ru.md)** · там же несовместимые пары и замечания про кооп.

---

## Two parts

### 🎮 [Mods](mods/) — if you want to play

Small modifications you can install and remove in seconds. Each one is a set of patch files the game loads by itself at startup. Nothing is injected into the running game, nothing of the game is replaced, and removing a mod means deleting its files.

→ **[English](mods/README.md)** · **[Русский](mods/README.ru.md)** · **[Download](../../releases?q=mods)**

### 🔧 [Tools](tools/) — if you want to know how it is made

A small selection of the scripts used while building these mods: reading a blueprint's compiled bytecode, checking generated worlds from the game log, running the game with live logging. You do **not** need any of this to install or play.

→ **[What each tool does](tools/README.md)** · **[Download](../../releases?q=tools)**

---

## Releases

Downloads live under [Releases](../../releases). The two parts are versioned separately, and the tag says which is which:

| Tag | What it contains |
| --- | --- |
| `mods-v…` | The mods: one folder per mod, plus the installer |
| `tools-v…` | The scripts, as a zip |

Release notes are written in English and Russian. / Заметки к релизам пишутся на английском и русском.

The mod files are also in this repository, under [`mods/`](mods/), if you prefer to grab a single one straight from the tree. The installer is only in the releases — executables are not kept in the repository.

---

## Credits and terms

Created by **96th_sava** ([github.com/96th-SAVA](https://github.com/96th-SAVA)). Автор — **96th_sava**.

**The mods** are published under [CC BY-NC 4.0](mods/LICENSE) — keep the credit, don't sell them. **The tools** are MIT ([tools/LICENSE](tools/LICENSE)) — do what you like with those.

In plain words, for the mods:

| | |
| --- | --- |
| ✅ Download, play, share the link to this page | |
| ✅ Include them in a guide or a video, with credit | |
| ✅ Change a mod and publish your version | credit 96th_sava as the author of the original, link here, say what you changed |
| ❌ Present them, or a version of them, as your own work | removing or replacing the author's name is the line |
| ❌ Sell them, or put them behind a paywall, donation wall, or an ad-locked link | |

Building on this work is welcome. Taking the name off it is not.

Full terms and the Russian wording: **[mods/LICENSE](mods/LICENSE)**.

**Условия, коротко.** Моды — [CC BY-NC 4.0](mods/LICENSE): указывать автора `96th_sava`, не продавать. Изменять и публиковать свою версию можно — с указанием автора оригинала, ссылкой сюда и пометкой, что именно изменено. Нельзя выдавать за свою работу и снимать имя автора. Инструменты — MIT, с ними делайте что хотите. Полный текст на русском — в [mods/LICENSE](mods/LICENSE).

## Legal and honest

- You need your own legitimate copy of the game. These files are useless without it.
- The patch files contain parts of the game's own content in modified form — that is unavoidable for this kind of modification. They are published for use with a legitimate copy of the game and for no other purpose. The terms above cover the author's own work in them, not the game's content, which belongs to its owners.
- **No complete game files are distributed here, and no decryption keys of any kind.** You cannot play, extract, or rebuild the game from anything in this repository or its releases.
- The game, its name, and its assets belong to their respective owners. This project claims no rights to them.
- If a rights holder objects to anything published here, open an issue and it will be taken down.

## Support

Use [Issues](../../issues) for problems and questions — in English or Russian, both are fine. Useful things to include: which mod you installed, how you installed it, and what the game did instead of what you expected.

There is no warranty of any kind. You install these at your own risk.
