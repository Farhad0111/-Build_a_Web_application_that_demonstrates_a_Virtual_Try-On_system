@echo off
echo Starting Virtual Try-On App (Streamlit)...
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install requirements if needed
if not exist "venv\Lib\site-packages\streamlit\" (
    echo Installing requirements...
    pip install -r requirements.txt
)

REM Start Streamlit app
echo Starting Streamlit app...
echo Open your browser and go to: http://localhost:8501
echo.
streamlit run streamlit_app.py

pause
