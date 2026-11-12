@echo off
cd /d "%~dp0site"
echo Maquette SAO AUTO Services : http://localhost:8790  (Ctrl+C pour arreter)
start "" http://localhost:8790/index.html
python -m http.server 8790
