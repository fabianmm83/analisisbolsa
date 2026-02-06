"""
Configuración global del sistema de trading
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# ========== PATHS ==========
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"
NOTEBOOKS_DIR = BASE_DIR / "notebooks"

# Crear directorios si no existen
for directory in [DATA_DIR, LOGS_DIR, NOTEBOOKS_DIR]:
    directory.mkdir(exist_ok=True)

# ========== TRADING CONFIG ==========
TRADING_CAPITAL = float(os.getenv("TRADING_CAPITAL", 5000))
MAX_RISK_PERCENT = float(os.getenv("MAX_RISK_PERCENT", 2))
DEFAULT_SYMBOLS = os.getenv("DEFAULT_SYMBOLS", "AAPL,MSFT,GOOGL,TSLA,NVDA").split(",")

# ========== API KEYS ==========
YAHOO_FINANCE_API = os.getenv("YAHOO_FINANCE_API", "")

# ========== LOGGING ==========
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# ========== VALIDAR CONFIG ==========
def validate_config():
    """Validar configuración mínima"""
    errors = []
    
    if TRADING_CAPITAL <= 0:
        errors.append("TRADING_CAPITAL debe ser mayor a 0")
    
    if MAX_RISK_PERCENT <= 0 or MAX_RISK_PERCENT > 100:
        errors.append("MAX_RISK_PERCENT debe estar entre 1 y 100")
    
    if not DEFAULT_SYMBOLS:
        errors.append("DEFAULT_SYMBOLS no puede estar vacío")
    
    return errors

if __name__ == "__main__":
    print("Configuración del sistema:")
    print(f"Base dir: {BASE_DIR}")
    print(f"Capital: ${TRADING_CAPITAL}")
    print(f"Riesgo máximo: {MAX_RISK_PERCENT}%")
    print(f"Símbolos: {', '.join(DEFAULT_SYMBOLS)}")
    
    errors = validate_config()
    if errors:
        print(f"\nErrores: {errors}")
    else:
        print("\n✓ Configuración válida")