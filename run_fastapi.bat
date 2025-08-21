@echo off
echo Starting Virtual Try-On App (FastAPI)...
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install requirements if needed
if not exist "venv\Lib\site-packages\fastapi\" (
    echo Installing requirements...
    pip install -r requirements.txt
)

REM Start FastAPI app
echo Starting FastAPI app...
echo Open your browser and go to: http://localhost:8000
echo API documentation available at: http://localhost:8000/docs
echo.
python main.py

pause
