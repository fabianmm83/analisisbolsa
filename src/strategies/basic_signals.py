# basic_signals.py - VERSIÓN CORREGIDA
import pandas as pd
import numpy as np
from datetime import datetime

class BasicTradingSignals:
    def __init__(self):
        # NO inicializar scraper aquí, se pasará como parámetro
        self.signals = []
    
    def analyze_stock(self, analysis_data):
        """
        Analizar datos de un stock individual
        analysis_data: Diccionario con datos técnicos del scraper
        """
        signals = []
        
        if not analysis_data:
            return signals
        
        # Señal 1: Cruce de medias móviles
        if analysis_data.get('sma_20', 0) > analysis_data.get('sma_50', 0):
            signals.append({
                'type': 'BULLISH_CROSS',
                'strength': 'MEDIUM',
                'message': f"SMA20 ({analysis_data.get('sma_20', 0):.2f}) > SMA50 ({analysis_data.get('sma_50', 0):.2f})"
            })
        
        # Señal 2: RSI extremo
        rsi = analysis_data.get('rsi', 50)
        if rsi < 30:
            signals.append({
                'type': 'OVERSOLD',
                'strength': 'STRONG',
                'message': f"RSI {rsi:.1f} - Posible rebote alcista"
            })
        elif rsi > 70:
            signals.append({
                'type': 'OVERBOUGHT',
                'strength': 'WARNING',
                'message': f"RSI {rsi:.1f} - Posible corrección bajista"
            })
        
        # Señal 3: Volatilidad alta
        volatility = analysis_data.get('volatility', 0)
        if volatility > 40:  # > 40% volatilidad anual
            signals.append({
                'type': 'HIGH_VOLATILITY',
                'strength': 'CAUTION',
                'message': f"Volatilidad alta: {volatility:.1f}% - Mayor riesgo"
            })
        
        # Señal 4: Precio vs SMA
        price = analysis_data.get('price', 0)
        sma_20 = analysis_data.get('sma_20', price)
        price_to_sma = ((price / sma_20) - 1) * 100 if sma_20 > 0 else 0
        
        if price_to_sma < -8:
            signals.append({
                'type': 'UNDERVALUED',
                'strength': 'MEDIUM',
                'message': f"Precio {price_to_sma:.1f}% debajo SMA20 - Posible oportunidad"
            })
        elif price_to_sma > 15:
            signals.append({
                'type': 'OVEREXTENDED',
                'strength': 'WARNING',
                'message': f"Precio {price_to_sma:.1f}% arriba SMA20 - Posible sobrecompra"
            })
        
        return signals
    
    def scan_market(self, market_data_dict):
        """
        Escanear múltiples stocks
        market_data_dict: Diccionario con {ticker: analysis_data}
        """
        all_signals = {}
        
        for ticker, analysis_data in market_data_dict.items():
            if analysis_data:  # Si hay datos
                signals = self.analyze_stock(analysis_data)
                if signals:  # Si hay señales
                    all_signals[ticker] = {
                        'analysis': analysis_data,
                        'signals': signals,
                        'timestamp': datetime.now().isoformat()
                    }
        
        return all_signals
    
    def generate_summary_report(self, market_signals):
        """Generar reporte resumen de señales"""
        if not market_signals:
            return "No se encontraron señales significativas"
        
        report = []
        report.append("📊 RESUMEN DE SEÑALES DE TRADING")
        report.append("=" * 50)
        
        strong_signals = 0
        medium_signals = 0
        warning_signals = 0
        
        for ticker, data in market_signals.items():
            for signal in data['signals']:
                if signal['strength'] == 'STRONG':
                    strong_signals += 1
                elif signal['strength'] == 'MEDIUM':
                    medium_signals += 1
                elif signal['strength'] in ['WARNING', 'CAUTION']:
                    warning_signals += 1
        
        report.append(f"🔔 Señales fuertes: {strong_signals}")
        report.append(f"🟡 Señales medias: {medium_signals}")
        report.append(f"⚠️  Advertencias: {warning_signals}")
        report.append("=" * 50)
        
        # Top oportunidades
        if strong_signals > 0:
            report.append("\n🎯 TOP OPORTUNIDADES (Señales FUERTES):")
            for ticker, data in market_signals.items():
                strong_sigs = [s for s in data['signals'] if s['strength'] == 'STRONG']
                if strong_sigs:
                    report.append(f"\n📈 {ticker}:")
                    for sig in strong_sigs:
                        report.append(f"   • {sig['type']}: {sig['message']}")
        
        return "\n".join(report)

# ============================================================================
# EJEMPLO DE USO CORRECTO
# ============================================================================

if __name__ == "__main__":
    # Ejemplo de cómo usar correctamente
    
    # 1. Primero necesitas obtener datos del scraper
    print("⚠️  NOTA: Este archivo necesita datos del scraper")
    print("   Uso correcto:")
    print("   from data_collection.advanced_scraper import AdvancedMarketData")
    print("   scraper = AdvancedMarketData()")
    print("   data = scraper.get_technical_indicators('AAPL')")
    print("   signals = BasicTradingSignals()")
    print("   analysis = signals.analyze_stock(data)")