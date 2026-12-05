@echo off
rem === Start the game's logging build with a live log window ===
rem
rem This patches nothing and injects nothing. It starts an executable that is
rem already part of the installed game, with logging flags. The build the store
rem launches may have logging stripped out at compile time; another build shipped
rem alongside it may still log. If your copy has no such build, this script has
rem nothing to start.
rem
rem The log is written to:  MISERY\Saved\Logs\MISERY.log
rem An existing log is rotated to MISERY-backup-<date>.log on first launch.
rem
rem EDIT THIS PATH to your own installation before use:

set GAME=C:\Program Files (x86)\Steam\steamapps\common\MISERY\MISERY\Binaries\Win64\MISERY.exe

if not exist "%GAME%" (
  echo Not found: %GAME%
  echo Open this file and set GAME to your own path.
  pause
  exit /b 1
)

rem -log            separate window with the live log
rem -FORCELOGFLUSH  write every line immediately instead of buffering
rem -windowed       so the log window is not hidden behind a fullscreen game
rem -LogCmds        per-category verbosity: silence the noise, raise what matters
rem
rem LogNavigationDirtyArea is silenced on purpose: left on, it is the large
rem majority of the log by volume and makes the window unreadable.

start "" "%GAME%" MISERY -log -FORCELOGFLUSH -windowed -ResX=1600 -ResY=900 ^
 -LogCmds="LogNavigationDirtyArea off, LogNavigation warning, LogWwiseFileHandler off, LogVoiceChatPro off, LogMovieScene off, LogMovieSceneECS off, LogActorComponent warning, LogStreaming warning, LogBlueprintUserMessages verbose, LogScript verbose, LogLevelStreaming verbose, LogWorld verbose, LogStreamableManager verbose"
