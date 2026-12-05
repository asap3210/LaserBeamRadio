@echo off
rem Builds laser_audio_player.exe (single file, no Python needed to run it).
rem Python is needed ONLY on this PC and ONLY to build it.
pip install pyserial sounddevice numpy scipy pyinstaller
pyinstaller --onefile --collect-all sounddevice --name laser_audio_player laser_audio_player.py
echo.
echo Done: dist\laser_audio_player.exe   (usage: laser_audio_player.exe COM5 --gain 30)
pause
