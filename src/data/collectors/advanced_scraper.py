# data_collection/advanced_scraper.py
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import numpy as np

class AdvancedMarketData:
    def __init__(self):
        self.watchlist_mx = ['ALSEA.MX', 'AMXLB.MX', 'BIMBOA.MX', 'NAFTRAC.1.MX']
        self.watchlist_us = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'NVDA', 'AMZN', 'META']
        
    def get_realtime_prices(self, delay_minutes=15):
        """Obtener precios 'casi' en tiempo real (delay 15min free)"""
        prices = {}
        
        for ticker in self.watchlist_mx + self.watchlist_us:
            try:
                stock = yf.Ticker(ticker)
                # Datos más recientes
                hist = stock.history(period='1d', interval='5m')
                if not hist.empty:
                    last_price = hist['Close'].iloc[-1]
                    change_pct = ((last_price / hist['Close'].iloc[0]) - 1) * 100
                    volume = hist['Volume'].iloc[-1]
                    
                    prices[ticker] = {
                        'price': round(last_price, 2),
                        'change_pct': round(change_pct, 2),
                        'volume': volume,
                        'last_update': datetime.now().strftime('%H:%M'),
                        'delay': f'{delay_minutes} min'
                    }
            except Exception as e:
                print(f"Error obteniendo {ticker}: {e}")
                
        return prices
    
    def get_technical_indicators(self, ticker, period='3mo'):
        """Calcular indicadores técnicos básicos"""
        data = yf.download(ticker, period=period)
        
        if data.empty:
            return None
            
        # Medias móviles
        data['SMA_20'] = data['Close'].rolling(window=20).mean()
        data['SMA_50'] = data['Close'].rolling(window=50).mean()
        
        # RSI (simplificado)
        delta = data['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        data['RSI'] = 100 - (100 / (1 + rs))
        
        # Volatilidad (ATR simplificado)
        high_low = data['High'] - data['Low']
        high_close = np.abs(data['High'] - data['Close'].shift())
        low_close = np.abs(data['Low'] - data['Close'].shift())
        ranges = pd.concat([high_low, high_close, low_close], axis=1)
        true_range = np.max(ranges, axis=1)
        data['ATR'] = true_range.rolling(window=14).mean()
        
        # Últimos valores
        latest = {
            'price': data['Close'].iloc[-1],
            'sma_20': data['SMA_20'].iloc[-1],
            'sma_50': data['SMA_50'].iloc[-1],
            'rsi': round(data['RSI'].iloc[-1], 2),
            'atr': round(data['ATR'].iloc[-1], 2),
            'volume_avg': int(data['Volume'].rolling(20).mean().iloc[-1]),
            'trend': 'BULLISH' if data['SMA_20'].iloc[-1] > data['SMA_50'].iloc[-1] else 'BEARISH'
        }
        
        return latest

# USO INMEDIATO:
scraper = AdvancedMarketData()

# 1. Precios actuales
current_prices = scraper.get_realtime_prices()
print("💰 PRECIOS ACTUALES:")
for ticker, data in current_prices.items():
    print(f"{ticker}: ${data['price']} ({data['change_pct']}%)")

# 2. Análisis técnico de ALSEA
alsea_analysis = scraper.get_technical_indicators('ALSEA.MX')
print(f"\n📊 ANÁLISIS ALSEA: {alsea_analysis}")