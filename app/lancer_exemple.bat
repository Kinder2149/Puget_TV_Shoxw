@echo off
rem Lance la regie avec l'EMISSION D'EXEMPLE (contenu\exemple\ : 2 elements par sequence, images et sons de demonstration).
rem Meme chose que lancer_regie.bat, mais sur le contenu d'exemple. Garder la fenetre ouverte ; Ctrl+C pour arreter.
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
rem Etat sauvegarde a part, pour ne pas melanger l'exemple et la vraie emission
python serveur.py --port %PORT% --exemple --donnees "%~dp0donnees_exemple"
pause
