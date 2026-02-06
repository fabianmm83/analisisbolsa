@echo off
echo ========================================
echo    CREANDO PROYECTO TRADING SYSTEM
echo ========================================
echo.

echo [1/6] Creando carpetas principales...
mkdir data 2>nul
mkdir notebooks 2>nul
mkdir src 2>nul
mkdir tests 2>nul
mkdir docs 2>nul
mkdir config 2>nul
mkdir logs 2>nul
mkdir .vscode 2>nul

echo [2/6] Creando subcarpetas de datos...
mkdir data\raw 2>nul
mkdir data\processed 2>nul
mkdir data\cache 2>nul
mkdir data\api_responses 2>nul

echo [3/6] Creando estructura src...
mkdir src\core 2>nul
mkdir src\data 2>nul
mkdir src\data\collectors 2>nul
mkdir src\data\processors 2>nul
mkdir src\data\storage 2>nul
mkdir src\models 2>nul
mkdir src\models\ml_models 2>nul
mkdir src\models\options_models 2>nul
mkdir src\models\risk_models 2>nul
mkdir src\strategies 2>nul
mkdir src\strategies\options_strategies 2>nul
mkdir src\strategies\execution 2>nul
mkdir src\strategies\backtesting 2>nul
mkdir src\web 2>nul
mkdir src\web\api 2>nul
mkdir src\web\api\endpoints 2>nul
mkdir src\web\api\middleware 2>nul
mkdir src\utils 2>nul
mkdir src\scripts 2>nul

echo [4/6] Creando archivos de configuración...
echo # Python > .gitignore
echo __pycache__/ >> .gitignore
echo *.py[cod] >> .gitignore
echo .venv/ >> .gitignore
echo .env >> .gitignore

echo pandas==2.0.3 > requirements.txt
echo numpy==1.24.3 >> requirements.txt
echo yfinance==0.2.28 >> requirements.txt
echo jupyter==1.0.0 >> requirements.txt

echo [5/6] Creando archivos Python básicos...
echo import os > src\core\config.py
echo print("Config module") >> src\core\config.py

echo import yfinance as yf > src\data\collectors\collector.py
echo. >> src\data\collectors\collector.py
echo class DataCollector: >> src\data\collectors\collector.py
echo     def get_data(self, symbol): >> src\data\collectors\collector.py
echo         return yf.download(symbol, period="1mo") >> src\data\collectors\collector.py

echo [6/6] Creando README y otros archivos...
echo # Trading System Project > README.md
echo. >> README.md
echo Para comenzar: pip install -r requirements.txt >> README.md

echo {} > .vscode\settings.json

echo ========================================
echo    PROYECTO CREADO EXITOSAMENTE!
echo ========================================
echo.
echo Ubicación: %CD%
echo.
echo Siguientes pasos:
echo 1. Instalar dependencias: pip install -r requirements.txt
echo 2. Probar: python src\data\collectors\collector.py
echo 3. Abrir VS Code: code .
echo.
pause