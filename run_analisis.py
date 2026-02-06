# run_analysis_corrected.py - Con símbolos correctos
import sys
import os
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime

# Agregar src al path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(current_dir, 'src')
if src_path not in sys.path:
    sys.path.insert(0, src_path)

# ============================================================================
# 1. SÍMBOLOS CORREGIDOS PARA YAHOO FINANCE
# ============================================================================

class MarketScraper:
    def __init__(self):
        # SÍMBOLOS CORREGIDOS para Yahoo Finance
        self.watchlist = {
            'ALSEA.MX': 'Grupo Alsea',
            'AMXL.MX': 'América Móvil',      # CORREGIDO: AMXL no AMXLB
            'BIMBOA.MX': 'Grupo Bimbo',
            'NAFTRAC.MX': 'ETF Naftrac',     # CORREGIDO: NAFTRAC no NAFTRAC.1
            'WALMEX.MX': 'Walmart México',
            'GFNORTEO.MX': 'Grupo Financiero'
        }
        
        # También probar estos símbolos alternativos
        self.alternative_symbols = {
            'AMXL.MX': 'AMXLB.MX',      # Yahoo usa AMXL, BMV usa AMXLB
            'NAFTRAC.MX': 'NAFTRAC.1.MX' # Yahoo usa NAFTRAC, BMV usa NAFTRAC.1
        }
    
    def get_stock_data(self, ticker, max_retries=2):
        """Obtener datos con reintentos y símbolos alternativos"""
        retries = 0
        
        while retries <= max_retries:
            try:
                print(f"   📡 Intentando con {ticker}...", end=' ')
                stock = yf.Ticker(ticker)
                hist = stock.history(period='1mo')
                
                if hist.empty or len(hist) < 5:
                    raise ValueError("Datos insuficientes")
                
                # Calcular indicadores
                current_price = hist['Close'].iloc[-1]
                
                # Medias móviles (solo si hay suficientes datos)
                if len(hist) >= 20:
                    sma_20 = hist['Close'].rolling(20).mean().iloc[-1]
                else:
                    sma_20 = current_price
                
                if len(hist) >= 50:
                    sma_50 = hist['Close'].rolling(50).mean().iloc[-1]
                else:
                    sma_50 = current_price
                
                # RSI
                if len(hist) >= 15:
                    delta = hist['Close'].diff()
                    gain = (delta.where(delta > 0, 0)).rolling(14).mean().iloc[-1]
                    loss = (-delta.where(delta < 0, 0)).rolling(14).mean().iloc[-1]
                    rsi = 100 - (100 / (1 + (gain/loss))) if loss != 0 else 50
                else:
                    rsi = 50
                
                print(f"✅")
                
                return {
                    'ticker': ticker,
                    'price': current_price,
                    'sma_20': sma_20,
                    'sma_50': sma_50,
                    'rsi': rsi,
                    'trend': 'ALCISTA' if sma_20 > sma_50 else 'BAJISTA',
                    'volumen': hist['Volume'].iloc[-1],
                    'cambio_diario': ((current_price / hist['Close'].iloc[-2] - 1) * 100) if len(hist) >= 2 else 0,
                    'max_semana': hist['High'].max(),
                    'min_semana': hist['Low'].min()
                }
                
            except Exception as e:
                print(f"❌ ({str(e)[:50]})")
                
                # Intentar con símbolo alternativo
                if ticker in self.alternative_symbols:
                    alternative = self.alternative_symbols[ticker]
                    print(f"   🔄 Probando símbolo alternativo: {alternative}")
                    ticker = alternative
                
                retries += 1
        
        return None

# ============================================================================
# 2. SISTEMA MEJORADO DE SEÑALES
# ============================================================================

class TradingSignals:
    def __init__(self):
        self.signals_history = []
    
    def analyze(self, data):
        """Analizar datos y generar señales"""
        signals = []
        
        if not data:
            return signals
        
        price = data.get('price', 0)
        rsi = data.get('rsi', 50)
        trend = data.get('trend', 'NEUTRAL')
        sma_20 = data.get('sma_20', price)
        
        # SEÑAL 1: RSI EXTREMO (FUERTE)
        if rsi < 30:
            signals.append({
                'type': 'SOBREVENTA',
                'strength': 'FUERTE',
                'message': f'RSI {rsi:.1f} - Oportunidad de COMPRA',
                'action': 'CONSIDERAR_COMPRA',
                'score': 8  # 1-10
            })
        elif rsi > 70:
            signals.append({
                'type': 'SOBRECOMPRA',
                'strength': 'FUERTE',
                'message': f'RSI {rsi:.1f} - Posible VENTA',
                'action': 'CONSIDERAR_VENTA',
                'score': 7
            })
        
        # SEÑAL 2: TENDENCIA (MEDIA)
        if trend == 'ALCISTA':
            signals.append({
                'type': 'TENDENCIA_ALCISTA',
                'strength': 'MEDIA',
                'message': 'SMA20 > SMA50 - Mercado alcista',
                'action': 'MANTENER_POSICIONES',
                'score': 6
            })
        else:
            signals.append({
                'type': 'TENDENCIA_BAJISTA',
                'strength': 'ADVERTENCIA',
                'message': 'SMA20 < SMA50 - Cautela',
                'action': 'REDUCIR_EXPOSICIÓN',
                'score': 4
            })
        
        # SEÑAL 3: PRECIO vs SMA20 (MEDIA)
        diff_pct = ((price / sma_20) - 1) * 100 if sma_20 > 0 else 0
        
        if diff_pct < -8:
            signals.append({
                'type': 'SUBAVALORADO',
                'strength': 'MEDIA',
                'message': f'Precio {diff_pct:.1f}% debajo SMA20 - Posible entrada',
                'action': 'BUSCAR_ENTRADA',
                'score': 6
            })
        elif diff_pct > 15:
            signals.append({
                'type': 'SOBREEXTENDIDO',
                'strength': 'ADVERTENCIA',
                'message': f'Precio {diff_pct:.1f}% arriba SMA20 - Posible toma de ganancias',
                'action': 'TOMAR_GANANCIAS',
                'score': 5
            })
        
        # SEÑAL 4: VOLUMEN (DÉBIL)
        volumen = data.get('volumen', 0)
        if volumen > 1000000:  # Más de 1M acciones
            signals.append({
                'type': 'ALTO_VOLUMEN',
                'strength': 'INFORMATIVO',
                'message': f'Volumen alto: {volumen:,} acciones',
                'action': 'MONITOREAR',
                'score': 3
            })
        
        # Ordenar por score (más altos primero)
        signals.sort(key=lambda x: x['score'], reverse=True)
        
        return signals
    
    def get_recommendation(self, signals):
        """Generar recomendación basada en señales"""
        if not signals:
            return 'NEUTRAL', 'Esperar mejores oportunidades'
        
        # Calcular score promedio
        scores = [s['score'] for s in signals]
        avg_score = sum(scores) / len(scores)
        
        # Buscar señales fuertes
        strong_signals = [s for s in signals if s['strength'] == 'FUERTE']
        
        if strong_signals:
            # Si hay señales fuertes de compra
            buy_signals = [s for s in strong_signals if 'COMPRA' in s['message'] or 'SOBREVENTA' in s['type']]
            if buy_signals:
                return 'COMPRA', 'Señales fuertes de compra detectadas'
            
            # Si hay señales fuertes de venta
            sell_signals = [s for s in strong_signals if 'VENTA' in s['message'] or 'SOBRECOMPRA' in s['type']]
            if sell_signals:
                return 'VENTA', 'Señales fuertes de venta detectadas'
        
        # Basado en score promedio
        if avg_score >= 7:
            return 'COMPRA', f'Score alto: {avg_score:.1f}/10'
        elif avg_score >= 5:
            return 'MANTENER', f'Score moderado: {avg_score:.1f}/10'
        elif avg_score >= 3:
            return 'CAUTELA', f'Score bajo: {avg_score:.1f}/10'
        else:
            return 'EVITAR', f'Score muy bajo: {avg_score:.1f}/10'

# ============================================================================
# 3. PROGRAMA PRINCIPAL MEJORADO
# ============================================================================

def main():
    print("🚀 SISTEMA AVANZADO DE ANÁLISIS DE TRADING")
    print("=" * 60)
    print(f"📅 Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print("=" * 60)
    
    # Inicializar
    scraper = MarketScraper()
    signal_generator = TradingSignals()
    
    print(f"\n📊 Analizando {len(scraper.watchlist)} activos del mercado mexicano...")
    print("-" * 60)
    
    # Analizar cada activo
    results = {}
    
    for ticker, nombre in scraper.watchlist.items():
        print(f"\n🔍 {nombre} ({ticker})")
        print("-" * 40)
        
        data = scraper.get_stock_data(ticker)
        
        if data:
            # Mostrar datos básicos
            price = data['price']
            rsi = data['rsi']
            trend = data['trend']
            
            print(f"   💰 Precio actual: ${price:.2f}")
            print(f"   📈 Cambio diario: {data['cambio_diario']:+.2f}%")
            print(f"   📊 RSI (14 días): {rsi:.1f}")
            print(f"   🎯 Tendencia: {trend}")
            print(f"   📦 Volumen: {data['volumen']:,}")
            print(f"   📊 SMA20: ${data['sma_20']:.2f}")
            print(f"   📊 SMA50: ${data['sma_50']:.2f}")
            
            # Generar señales
            ticker_signals = signal_generator.analyze(data)
            
            if ticker_signals:
                # Mostrar señales
                print(f"   🔔 Señales ({len(ticker_signals)}):")
                
                for signal in ticker_signals:
                    strength = signal['strength']
                    emoji = "🟢" if strength == 'FUERTE' else "🟡" if strength == 'MEDIA' else "⚪" if strength == 'INFORMATIVO' else "🔴"
                    
                    print(f"      {emoji} [{signal['type']}] {signal['message']}")
                    print(f"         📋 Acción sugerida: {signal['action']}")
                    print(f"         ⭐ Score: {signal['score']}/10")
                
                # Generar recomendación
                recommendation, reason = signal_generator.get_recommendation(ticker_signals)
                rec_emoji = "🟢" if recommendation == 'COMPRA' else "🟡" if recommendation == 'MANTENER' else "🔴"
                
                print(f"   🎯 Recomendación: {rec_emoji} {recommendation}")
                print(f"      📝 Razón: {reason}")
                
                results[ticker] = {
                    'data': data,
                    'signals': ticker_signals,
                    'recommendation': recommendation
                }
                
                # Guardar en historial
                signal_generator.signals_history.append({
                    'timestamp': datetime.now().isoformat(),
                    'ticker': ticker,
                    'signals': ticker_signals,
                    'recommendation': recommendation
                })
                
            else:
                print("   ⚠️  Sin señales significativas")
                results[ticker] = {
                    'data': data,
                    'signals': [],
                    'recommendation': 'NEUTRAL'
                }
        else:
            print(f"   ❌ No se pudieron obtener datos para {ticker}")
            print(f"   💡 Sugerencia: Verificar símbolo en Yahoo Finance")
    
    # ============================================================================
    # 4. REPORTE FINAL DETALLADO
    # ============================================================================
    
    print("\n" + "=" * 60)
    print("📋 REPORTE FINAL DE ANÁLISIS")
    print("=" * 60)
    
    # Estadísticas
    total_assets = len(scraper.watchlist)
    successful_assets = len([r for r in results.values() if r.get('data')])
    total_signals = sum(len(r.get('signals', [])) for r in results.values() if r.get('data'))
    
    strong_signals = sum(1 for r in results.values() 
                        for s in r.get('signals', []) 
                        if s.get('strength') == 'FUERTE')
    
    buy_recommendations = sum(1 for r in results.values() 
                             if r.get('recommendation') == 'COMPRA')
    
    print(f"📈 Activos en watchlist: {total_assets}")
    print(f"✅ Activos analizados exitosamente: {successful_assets}")
    print(f"🔔 Señales totales generadas: {total_signals}")
    print(f"🟢 Señales FUERTES: {strong_signals}")
    print(f"🟢 Recomendaciones de COMPRA: {buy_recommendations}")
    
    # Top oportunidades (señales fuertes o recomendaciones de compra)
    print("\n🎯 OPORTUNIDADES DESTACADAS:")
    print("-" * 40)
    
    opportunities = []
    for ticker, result in results.items():
        if result.get('recommendation') == 'COMPRA':
            nombre = scraper.watchlist.get(ticker, ticker)
            price = result['data']['price'] if result.get('data') else 0
            rsi = result['data']['rsi'] if result.get('data') else 50
            
            # Encontrar la mejor señal
            best_signal = None
            if result.get('signals'):
                best_signal = max(result['signals'], key=lambda x: x.get('score', 0))
            
            opportunities.append({
                'ticker': ticker,
                'nombre': nombre,
                'price': price,
                'rsi': rsi,
                'signal': best_signal
            })
    
    if opportunities:
        for opp in opportunities:
            print(f"\n📈 {opp['ticker']} - {opp['nombre']}")
            print(f"   💰 Precio: ${opp['price']:.2f}")
            print(f"   📊 RSI: {opp['rsi']:.1f}")
            print(f"   🎯 Recomendación: 🟢 COMPRA")
            
            if opp['signal']:
                print(f"   🔔 Mejor señal: {opp['signal']['message']}")
                print(f"      📋 Acción: {opp['signal']['action']}")
    else:
        print("   ⚠️  No se encontraron oportunidades destacadas")
        print("   💡 Sugerencia: Esperar mejores condiciones de mercado")
    
    # Resumen por tendencia
    print("\n📊 RESUMEN POR TENDENCIA:")
    print("-" * 40)
    
    bullish_count = sum(1 for r in results.values() 
                       if r.get('data') and r['data'].get('trend') == 'ALCISTA')
    bearish_count = sum(1 for r in results.values() 
                       if r.get('data') and r['data'].get('trend') == 'BAJISTA')
    
    print(f"   📈 Mercados ALCISTAS: {bullish_count}")
    print(f"   📉 Mercados BAJISTAS: {bearish_count}")
    
    # Resumen RSI
    print("\n📊 RESUMEN RSI (Sobrecompra/Sobreventa):")
    print("-" * 40)
    
    oversold_count = sum(1 for r in results.values() 
                        if r.get('data') and r['data'].get('rsi', 50) < 30)
    overbought_count = sum(1 for r in results.values() 
                          if r.get('data') and r['data'].get('rsi', 50) > 70)
    normal_count = sum(1 for r in results.values() 
                      if r.get('data') and 30 <= r['data'].get('rsi', 50) <= 70)
    
    print(f"   🟢 Sobreventa (RSI < 30): {oversold_count}")
    print(f"   🔴 Sobrecompra (RSI > 70): {overbought_count}")
    print(f"   ⚪ Normal (RSI 30-70): {normal_count}")
    
    # Guardar reporte en archivo
    print("\n" + "=" * 60)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    report_filename = f"reports/analisis_mercado_{timestamp}.txt"
    
    os.makedirs('reports', exist_ok=True)
    
    with open(report_filename, 'w', encoding='utf-8') as f:
        f.write(f"REPORTE DE ANÁLISIS DE MERCADO\n")
        f.write(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")
        
        for ticker, result in results.items():
            if result.get('data'):
                f.write(f"{ticker} - {scraper.watchlist.get(ticker, '')}\n")
                f.write(f"  Precio: ${result['data']['price']:.2f}\n")
                f.write(f"  RSI: {result['data']['rsi']:.1f}\n")
                f.write(f"  Tendencia: {result['data']['trend']}\n")
                f.write(f"  Recomendación: {result.get('recommendation', 'NEUTRAL')}\n")
                
                if result.get('signals'):
                    f.write(f"  Señales:\n")
                    for signal in result['signals']:
                        f.write(f"    • {signal['type']}: {signal['message']}\n")
                f.write("\n")
    
    print(f"💾 Reporte guardado en: {report_filename}")
    print(f"✅ Análisis completado: {datetime.now().strftime('%H:%M:%S')}")
    print("=" * 60)

# ============================================================================
# 5. EJECUCIÓN
# ============================================================================

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️  Análisis interrumpido por el usuario")
    except Exception as e:
        print(f"\n💥 ERROR: {e}")
        import traceback
        traceback.print_exc()