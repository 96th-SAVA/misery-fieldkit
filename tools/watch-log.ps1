# === Follow the game log live, keep only the interesting lines ===
#
# Colours the lines in this window and mirrors the same lines into a plain text
# file, so a second reader (an editor, a script, another window) can follow along
# without competing for the console.
#
# Usage:
#   powershell -File watch-log.ps1 -Log "<path>\MISERY.log" -Feed .\feed.txt
#
# Stop it with Ctrl+C. The feed file is overwritten on each start.

param(
    [string]$Log  = 'C:\Program Files (x86)\Steam\steamapps\common\MISERY\MISERY\Saved\Logs\MISERY.log',
    [string]$Feed = '.\feed.txt',

    # What counts as interesting: world generation, level streaming, prints
    # coming from blueprints, and anything that looks like a problem.
    [string]$Keep = 'WorldPresets|LevelStreaming|LogWorld:|BlueprintUserMessages|LogScript|Warning|Error'
)

if (-not (Test-Path $Log)) {
    Write-Host "No log yet at $Log - start the game first (see run-dev.bat)." -ForegroundColor Yellow
}
while (-not (Test-Path $Log)) { Start-Sleep -Milliseconds 500 }

"--- feed start $(Get-Date -Format s) ---" | Out-File $Feed -Encoding utf8
Write-Host "following $Log" -ForegroundColor DarkGray
Write-Host "mirroring to $Feed" -ForegroundColor DarkGray

Get-Content $Log -Wait -Tail 0 | ForEach-Object {
    if ($_ -match $Keep) {
        $colour = 'Gray'
        if     ($_ -match 'Error')                 { $colour = 'Red' }
        elseif ($_ -match 'Warning')               { $colour = 'Yellow' }
        elseif ($_ -match 'WorldPresets')          { $colour = 'Cyan' }
        elseif ($_ -match 'BlueprintUserMessages') { $colour = 'Green' }
        Write-Host $_ -ForegroundColor $colour
        Add-Content -Path $Feed -Value $_ -Encoding utf8
    }
}
