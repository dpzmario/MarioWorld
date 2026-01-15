@echo off
setlocal

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt

pyinstaller --onefile --name autoclicker autoclicker.py

echo.
echo Build complete. Find the .exe in the dist folder.
endlocal
