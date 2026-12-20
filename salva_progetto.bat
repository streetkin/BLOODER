@echo off
cd /d "%~dp0"
echo [Blooder] Verifica database, controllo anti-chiavi e dati personali, esportazione catalogo...
rem --stage aggiunge solo: modifiche a file gia tracciati + file nuovi in skills/ static/ tests/ docs/ .agents/skills/
python sync_libreria.py --stage
if errorlevel 1 (
    echo [ERRORE] Controllo fallito o chiave/dato personale rilevato! Salvataggio bloccato per sicurezza.
    if /i not "%~1"=="--auto" pause
    exit /b 1
)

git diff --cached --quiet
if not errorlevel 1 (
    echo [Blooder] Nessuna nuova modifica locale da registrare.
    if /i not "%~1"=="--auto" pause
    exit /b 0
)

if /i not "%~1"=="--auto" (
    choice /C SN /M "Confermi commit e invio a GitHub dei file elencati sopra"
    if errorlevel 2 (
        echo [Blooder] Annullato. I file restano in stage: controlla con git status.
        pause
        exit /b 1
    )
)

git commit -m "Aggiornamento libreria Blooder - %date% %time%"
echo [Blooder] Punto di salvataggio locale creato.

git remote get-url origin >nul 2>&1
if not errorlevel 1 (
    echo [Blooder] Sincronizzazione con GitHub sul ramo main...
    git push -u origin HEAD:main
    if errorlevel 1 (
        echo [AVVISO] Salvataggio locale riuscito, ma invio a GitHub non completato. Controlla la connessione.
    ) else (
        echo [Blooder] Libreria pubblicata e allineata su GitHub con successo!
    )
)

if /i not "%~1"=="--auto" pause
