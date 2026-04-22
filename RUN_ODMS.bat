@echo off
TITLE ODMS Command Center Bootloader

echo ========================================================
echo IGNITING ODMS MEDICAL NETWORK - SECURE BOOT
echo ========================================================
echo.
echo Installing core dependencies onto your node...
pip install -r requirements.txt --quiet
echo Dependencies validated.
echo.
echo Starting FastAPI Core Matching Server...
echo DO NOT CLOSE THIS TERMINAL WINDOW!
echo.
echo --------------------------------------------------------
echo ACCESS THE APPLICATION AT:
echo --^> http://127.0.0.1:8000 ^<--
echo --------------------------------------------------------
echo.
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload

pause
