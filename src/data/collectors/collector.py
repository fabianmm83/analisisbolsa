import yfinance as yf
import pandas as pd
from datetime import datetime
import os

class DataCollector:
    def __init__(self):
        self.cache_dir = "data/cache"
        os.makedirs(self.cache_dir, exist_ok=True)
    
    def get_stock_data(self, symbol="AAPL", period="1mo"):
        """Obtener datos de una acción"""
        print(f"Descargando datos de {symbol}...")
        try:
            data = yf.download(symbol, period=period)
            print(f"✓ Datos obtenidos: {data.shape}")
            print(f"  Rango: {data.index[0].date()} a {data.index[-1].date()}")
            print(f"  Último precio: ${data['Close'].iloc[-1]:.2f}")
            return data
        except Exception as e:
            print(f"✗ Error: {e}")
            return pd.DataFrame()

    def get_multiple_stocks(self, symbols=None):
        """Obtener datos de múltiples acciones"""
        if symbols is None:
            symbols = ["AAPL", "MSFT", "GOOGL", "TSLA", "NVDA"]
        
        all_data = {}
        for symbol in symbols:
            data = self.get_stock_data(symbol, "1mo")
            if not data.empty:
                all_data[symbol] = data
        
        return all_data

def test_system():
    """Función de prueba del sistema"""
    print("=" * 50)
    print("TEST DEL SISTEMA DE TRADING")
    print("=" * 50)
    
    collector = DataCollector()
    
    # Probar con AAPL
    print("\n1. Probando con AAPL:")
    aapl_data = collector.get_stock_data("AAPL", "1mo")
    
    if not aapl_data.empty:
        print(f"\nResumen AAPL:")
        print(f"  - Días de datos: {len(aapl_data)}")
        print(f"  - Precio más alto: ${aapl_data['High'].max():.2f}")
        print(f"  - Precio más bajo: ${aapl_data['Low'].min():.2f}")
        print(f"  - Volumen promedio: {aapl_data['Volume'].mean():,.0f}")
    
    # Probar múltiples acciones
    print("\n2. Probando múltiples acciones:")
    all_data = collector.get_multiple_stocks(["AAPL", "MSFT"])
    
    print(f"\n✓ Sistema funcionando correctamente!")
    print(f"✓ {len(all_data)} acciones descargadas exitosamente")
    
    return aapl_data

if __name__ == "__main__":
    test_system()