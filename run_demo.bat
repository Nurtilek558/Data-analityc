```bat
@echo off
call venv\Scripts\activate
pip install -r requirements.txt
python src\forecast_2024.py
pause