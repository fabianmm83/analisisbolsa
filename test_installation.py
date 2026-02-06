
import sys
print(f"Python: {sys.version}")

try:
    import pandas as pd
    print("✓ pandas instalado")
except ImportError as e:
    print(f"✗ pandas error: {e}")

try:
    import yfinance as yf
    print("✓ yfinance instalado")
    
    # Probar descarga
    data = yf.download("AAPL", period="7d")
    print(f"✓ Datos descargados: {data.shape}")
except ImportError as e:
    print(f"✗ yfinance error: {e}")
except Exception as e:
    print(f"✗ Error descargando datos: {e}")
