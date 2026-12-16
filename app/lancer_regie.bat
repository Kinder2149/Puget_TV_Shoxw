@echo off
rem Lance la regie PUGET TV SHOW : serveur local + page TV en plein ecran (Chrome, son autorise).
rem Double-clic sur ce fichier. Garder cette fenetre ouverte pendant l'emission ; Ctrl+C pour arreter.
cd /d "%~dp0"
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
set PORT=8080
set CHROME=C:\Program Files\Google\Chrome\Application\chrome.exe
if not exist "%CHROME%" set CHROME=C:\Program Files (x86)\Google\Chrome\Application\chrome.exe
if exist "%CHROME%" (
  start "" cmd /c "timeout /t 2 /nobreak >nul & "%CHROME%" --start-fullscreen --autoplay-policy=no-user-gesture-required --user-data-dir="%TEMP%\puget_tv_chrome" http://localhost:%PORT%/tv/"
) else (
  start "" cmd /c "timeout /t 2 /nobreak >nul & start http://localhost:%PORT%/tv/"
)
python serveur.py --port %PORT%
pause
