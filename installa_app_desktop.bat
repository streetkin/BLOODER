@echo off
setlocal
chcp 65001 >nul
set "ROOT=%~dp0"
if "%ROOT:~-1%"=="\" set "ROOT=%ROOT:~0,-1%"

echo ========================================================
echo   BLOODER - Installazione App Desktop Windows (1 clic)
echo ========================================================
echo.

where pythonw.exe >nul 2>&1
if errorlevel 1 (
    echo [ERRORE] pythonw.exe non trovato nel PATH.
    echo Installa Python 3.10+ da https://www.python.org/downloads/ selezionando "Add Python to PATH".
    pause
    exit /b 1
)

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$pyw = (Get-Command pythonw.exe).Source;" ^
  "$root = '%ROOT%';" ^
  "$launcher = Join-Path $root 'launch_blooder.pyw';" ^
  "$ico = Join-Path $root 'blooder_desktop.ico';" ^
  "$ws = New-Object -ComObject WScript.Shell;" ^
  "$targets = @((Join-Path ([Environment]::GetFolderPath('Desktop')) 'BLOODER.lnk'), (Join-Path ([Environment]::GetFolderPath('Programs')) 'BLOODER.lnk'));" ^
  "foreach ($t in $targets) {" ^
  "  $sc = $ws.CreateShortcut($t);" ^
  "  $sc.TargetPath = $pyw;" ^
  "  $sc.Arguments = '\"' + $launcher + '\"';" ^
  "  $sc.WorkingDirectory = $root;" ^
  "  if (Test-Path $ico) { $sc.IconLocation = $ico + ',0' };" ^
  "  $sc.Description = 'BLOODER - Libreria Aperta Skill e Arsenale';" ^
  "  $sc.Save();" ^
  "  Write-Output ('[OK] Creato collegamento: ' + $t);" ^
  "}"

if errorlevel 1 (
    echo [ERRORE] Creazione collegamento non riuscita.
    pause
    exit /b 1
)

echo.
echo [FATTO] Trovi ora l'icona BLOODER sul Desktop e nel Menu Start!
echo Doppio clic per aprire l'app senza finestre di terminale (si spegne da sola alla chiusura).
echo.
if /i not "%~1"=="--auto" pause
endlocal
