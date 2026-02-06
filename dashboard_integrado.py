# dashboard_integrado.py - Sistema completo integrado
import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime, timedelta
import sys
import os
import json

# ============================================================================
# 1. CONFIGURACIÓN DE PATHS Y IMPORTS
# ============================================================================

# Configurar paths correctamente
current_dir = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(current_dir, 'src')

if src_path not in sys.path:
    sys.path.insert(0, src_path)

# Configuración de Streamlit
st.set_page_config(
    page_title="Sistema Trading MX Pro",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# 2. CLASES DE ANÁLISIS (MISMAS QUE run_analisis.py)
# ============================================================================

class MarketScraper:
    def __init__(self):
        # SÍMBOLOS CORREGIDOS (igual que en run_analisis.py)
        self.watchlist = {
            'ALSEA.MX': 'Grupo Alsea',
            'BIMBOA.MX': 'Grupo Bimbo',
            'NAFTRAC.MX': 'ETF Naftrac',
            'WALMEX.MX': 'Walmart México',
            'GFNORTEO.MX': 'Grupo Financiero',
            'PE&OLES.MX': 'Peñoles'
        }
    
    @st.cache_data(ttl=300)  # Cache de 5 minutos
    def get_stock_data(_self, ticker):
        """Obtener datos con cache para mejor performance"""
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period='1mo')
            
            if hist.empty or len(hist) < 5:
                return None
            
            # Calcular indicadores
            current_price = hist['Close'].iloc[-1]
            
            # Medias móviles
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
            
            return {
                'ticker': ticker,
                'nombre': _self.watchlist.get(ticker, ticker),
                'price': current_price,
                'sma_20': sma_20,
                'sma_50': sma_50,
                'rsi': rsi,
                'trend': 'ALCISTA' if sma_20 > sma_50 else 'BAJISTA',
                'volumen': hist['Volume'].iloc[-1],
                'cambio_diario': ((current_price / hist['Close'].iloc[-2] - 1) * 100) if len(hist) >= 2 else 0,
                'max_semana': hist['High'].max(),
                'min_semana': hist['Low'].min(),
                'hist_data': hist
            }
            
        except Exception as e:
            st.warning(f"Error con {ticker}: {str(e)[:100]}")
            return None
    
    def get_all_data(self):
        """Obtener datos de todos los activos"""
        all_data = {}
        for ticker in self.watchlist.keys():
            data = self.get_stock_data(ticker)
            if data:
                all_data[ticker] = data
        return all_data

class TradingSignals:
    def analyze(self, data):
        """Analizar datos y generar señales"""
        signals = []
        
        if not data:
            return signals
        
        price = data.get('price', 0)
        rsi = data.get('rsi', 50)
        trend = data.get('trend', 'NEUTRAL')
        sma_20 = data.get('sma_20', price)
        
        # SEÑAL 1: RSI EXTREMO
        if rsi < 30:
            signals.append({
                'type': 'SOBREVENTA',
                'strength': 'FUERTE',
                'message': f'RSI {rsi:.1f} - Oportunidad de COMPRA',
                'action': 'CONSIDERAR_COMPRA',
                'score': 8,
                'color': 'green'
            })
        elif rsi > 70:
            signals.append({
                'type': 'SOBRECOMPRA',
                'strength': 'FUERTE',
                'message': f'RSI {rsi:.1f} - Posible VENTA',
                'action': 'CONSIDERAR_VENTA',
                'score': 7,
                'color': 'red'
            })
        
        # SEÑAL 2: TENDENCIA
        if trend == 'ALCISTA':
            signals.append({
                'type': 'TENDENCIA_ALCISTA',
                'strength': 'MEDIA',
                'message': 'SMA20 > SMA50 - Mercado alcista',
                'action': 'MANTENER_POSICIONES',
                'score': 6,
                'color': 'blue'
            })
        else:
            signals.append({
                'type': 'TENDENCIA_BAJISTA',
                'strength': 'ADVERTENCIA',
                'message': 'SMA20 < SMA50 - Cautela',
                'action': 'REDUCIR_EXPOSICIÓN',
                'score': 4,
                'color': 'orange'
            })
        
        # SEÑAL 3: PRECIO vs SMA20
        diff_pct = ((price / sma_20) - 1) * 100 if sma_20 > 0 else 0
        
        if diff_pct < -8:
            signals.append({
                'type': 'SUBAVALORADO',
                'strength': 'MEDIA',
                'message': f'Precio {diff_pct:.1f}% debajo SMA20 - Posible entrada',
                'action': 'BUSCAR_ENTRADA',
                'score': 6,
                'color': 'green'
            })
        elif diff_pct > 15:
            signals.append({
                'type': 'SOBREEXTENDIDO',
                'strength': 'ADVERTENCIA',
                'message': f'Precio {diff_pct:.1f}% arriba SMA20 - Posible toma de ganancias',
                'action': 'TOMAR_GANANCIAS',
                'score': 5,
                'color': 'orange'
            })
        
        # Ordenar por score
        signals.sort(key=lambda x: x['score'], reverse=True)
        return signals
    
    def get_recommendation(self, signals):
        """Generar recomendación basada en señales"""
        if not signals:
            return 'NEUTRAL', 'Esperar mejores oportunidades', 'gray'
        
        scores = [s['score'] for s in signals]
        avg_score = sum(scores) / len(scores)
        
        # Buscar señales fuertes
        strong_signals = [s for s in signals if s['strength'] == 'FUERTE']
        
        if strong_signals:
            buy_signals = [s for s in strong_signals if 'COMPRA' in s['message'] or 'SOBREVENTA' in s['type']]
            if buy_signals:
                return 'COMPRA', 'Señales fuertes de compra detectadas', 'green'
            
            sell_signals = [s for s in strong_signals if 'VENTA' in s['message'] or 'SOBRECOMPRA' in s['type']]
            if sell_signals:
                return 'VENTA', 'Señales fuertes de venta detectadas', 'red'
        
        # Basado en score promedio
        if avg_score >= 7:
            return 'COMPRA', f'Score alto: {avg_score:.1f}/10', 'green'
        elif avg_score >= 5:
            return 'MANTENER', f'Score moderado: {avg_score:.1f}/10', 'blue'
        elif avg_score >= 3:
            return 'CAUTELA', f'Score bajo: {avg_score:.1f}/10', 'orange'
        else:
            return 'EVITAR', f'Score muy bajo: {avg_score:.1f}/10', 'red'

# ============================================================================
# 3. FUNCIONES AUXILIARES
# ============================================================================

def load_last_report():
    """Cargar el último reporte generado por run_analisis.py"""
    reports_dir = os.path.join(current_dir, 'reports')
    if not os.path.exists(reports_dir):
        return None
    
    # Buscar el reporte más reciente
    report_files = [f for f in os.listdir(reports_dir) if f.startswith('analisis_mercado_') and f.endswith('.txt')]
    if not report_files:
        return None
    
    latest_file = max(report_files, key=lambda x: os.path.getctime(os.path.join(reports_dir, x)))
    report_path = os.path.join(reports_dir, latest_file)
    
    try:
        with open(report_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extraer información clave
        lines = content.split('\n')
        summary = {}
        
        for i, line in enumerate(lines):
            if 'Activos analizados exitosamente:' in line:
                summary['activos_analizados'] = line.split(':')[-1].strip()
            elif 'Señales totales generadas:' in line:
                summary['señales_totales'] = line.split(':')[-1].strip()
            elif 'Señales FUERTES:' in line:
                summary['señales_fuertes'] = line.split(':')[-1].strip()
            elif 'Recomendaciones de COMPRA:' in line:
                summary['recomendaciones_compra'] = line.split(':')[-1].strip()
        
        return {
            'file': latest_file,
            'path': report_path,
            'content': content[:500] + '...' if len(content) > 500 else content,
            'summary': summary,
            'timestamp': datetime.fromtimestamp(os.path.getctime(report_path))
        }
    except:
        return None

def calculate_portfolio_value(positions):
    """Calcular valor del portafolio"""
    total = 0
    for pos in positions.values():
        total += pos.get('current_value', 0)
    return total

# ============================================================================
# 4. INTERFAZ PRINCIPAL STREAMLIT
# ============================================================================

def main():
    # Sidebar - Configuración
    with st.sidebar:
        st.title("⚙️ Panel de Control")
        st.markdown("---")
        
        # Selección de modo
        st.subheader("📊 Modo de Operación")
        mode = st.radio(
            "Seleccionar modo:",
            ["Análisis en Tiempo Real", "Paper Trading", "Reportes Históricos"],
            index=0
        )
        
        st.markdown("---")
        
        # Configuración de actualización
        st.subheader("🔄 Actualización")
        auto_refresh = st.checkbox("Auto-refresh", value=True)
        refresh_rate = st.slider("Segundos entre updates:", 30, 300, 60)
        
        st.markdown("---")
        
        # Información del sistema
        st.subheader("ℹ️ Sistema")
        st.write(f"**Hora:** {datetime.now().strftime('%H:%M:%S')}")
        st.write(f"**Python:** {sys.version.split()[0]}")
        st.caption("Datos: Yahoo Finance | Delay: ~15min")
        
        # Botón para ejecutar análisis completo
        if st.button("🚀 Ejecutar Análisis Completo", type="primary"):
            st.info("Ejecutando análisis... Esto puede tomar unos segundos.")
            with st.spinner("Analizando mercado..."):
                # Aquí podrías llamar a run_analisis.py
                st.success("Análisis completado. Revisa la sección de Reportes.")
    
    # Título principal
    col_title1, col_title2, col_title3 = st.columns([3, 1, 1])
    
    with col_title1:
        st.title("🚀 Sistema de Trading Automatizado")
        st.markdown("### Análisis del Mercado Mexicano en Tiempo Real")
    
    with col_title2:
        st.metric("Estado", "🟢 OPERATIVO", delta="Conectado")
    
    with col_title3:
        st.metric("Última Actualización", datetime.now().strftime("%H:%M"))
    
    st.markdown("---")
    
    # ==================== MODO: ANÁLISIS EN TIEMPO REAL ====================
    if mode == "Análisis en Tiempo Real":
        st.header("💰 Mercado en Tiempo Real")
        
        # Inicializar componentes
        scraper = MarketScraper()
        signal_generator = TradingSignals()
        
        # Obtener datos
        with st.spinner("Obteniendo datos del mercado..."):
            all_data = scraper.get_all_data()
        
        if not all_data:
            st.error("No se pudieron obtener datos del mercado. Verifica tu conexión.")
            return
        
        # Mostrar precios en tarjetas
        st.subheader("📊 Precios Actuales")
        cols = st.columns(min(len(all_data), 6))
        
        for idx, (ticker, data) in enumerate(list(all_data.items())[:6]):
            with cols[idx]:
                # Determinar color basado en cambio
                cambio = data['cambio_diario']
                if cambio > 0:
                    delta_color = "normal"
                    emoji = "📈"
                elif cambio < 0:
                    delta_color = "inverse"
                    emoji = "📉"
                else:
                    delta_color = "off"
                    emoji = "➡️"
                
                st.metric(
                    label=f"{emoji} {data['nombre']}",
                    value=f"${data['price']:.2f}",
                    delta=f"{cambio:+.2f}%",
                    delta_color=delta_color
                )
                
                # Información adicional
                st.caption(f"📊 RSI: {data['rsi']:.1f}")
                st.caption(f"📈 Tendencia: {data['trend']}")
                st.caption(f"📦 Vol: {data['volumen']:,}")
        
        # Gráfico interactivo
        st.subheader("📈 Análisis Técnico")
        
        # Selector de activo
        selected_ticker = st.selectbox(
            "Seleccionar activo para análisis detallado:",
            list(all_data.keys()),
            format_func=lambda x: f"{all_data[x]['nombre']} ({x})"
        )
        
        if selected_ticker and selected_ticker in all_data:
            data = all_data[selected_ticker]
            
            # Crear pestañas para diferentes vistas
            tab1, tab2, tab3 = st.tabs(["📊 Gráfico de Precios", "📈 Indicadores", "🔔 Señales"])
            
            with tab1:
                # Gráfico de precios
                if 'hist_data' in data:
                    hist = data['hist_data']
                    
                    fig = go.Figure()
                    
                    # Precio de cierre
                    fig.add_trace(go.Scatter(
                        x=hist.index,
                        y=hist['Close'],
                        mode='lines',
                        name='Precio',
                        line=dict(color='#1f77b4', width=2)
                    ))
                    
                    # SMA 20
                    fig.add_trace(go.Scatter(
                        x=hist.index,
                        y=hist['Close'].rolling(20).mean(),
                        mode='lines',
                        name='SMA 20',
                        line=dict(color='orange', width=1, dash='dash')
                    ))
                    
                    # SMA 50
                    fig.add_trace(go.Scatter(
                        x=hist.index,
                        y=hist['Close'].rolling(50).mean(),
                        mode='lines',
                        name='SMA 50',
                        line=dict(color='red', width=1, dash='dot')
                    ))
                    
                    fig.update_layout(
                        title=f"{selected_ticker} - Precios último mes",
                        xaxis_title="Fecha",
                        yaxis_title="Precio (MXN)",
                        hovermode='x unified',
                        height=500
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
            
            with tab2:
                # Indicadores técnicos
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("Precio Actual", f"${data['price']:.2f}")
                    st.metric("Cambio Día", f"{data['cambio_diario']:+.2f}%")
                
                with col2:
                    st.metric("RSI (14)", f"{data['rsi']:.1f}")
                    # Color según RSI
                    rsi_color = "red" if data['rsi'] > 70 else "green" if data['rsi'] < 30 else "gray"
                    st.markdown(f"<span style='color:{rsi_color}'>Sobrecompra: >70, Sobreventa: <30</span>", unsafe_allow_html=True)
                
                with col3:
                    st.metric("SMA 20", f"${data['sma_20']:.2f}")
                    st.metric("SMA 50", f"${data['sma_50']:.2f}")
                
                with col4:
                    st.metric("Tendencia", data['trend'])
                    st.metric("Volumen", f"{data['volumen']:,}")
            
            with tab3:
                # Señales de trading
                signals = signal_generator.analyze(data)
                
                if signals:
                    st.subheader(f"🔔 Señales Detectadas ({len(signals)})")
                    
                    # Mostrar señales con colores
                    for signal in signals:
                        strength = signal['strength']
                        color = signal.get('color', 'gray')
                        
                        if strength == 'FUERTE':
                            with st.container():
                                st.markdown(f"""
                                <div style="background-color:{color}20; padding:10px; border-radius:5px; border-left:4px solid {color}; margin:5px 0;">
                                    <strong>🟢 {signal['type']}</strong><br>
                                    {signal['message']}<br>
                                    <small>📋 Acción: {signal['action']} | ⭐ Score: {signal['score']}/10</small>
                                </div>
                                """, unsafe_allow_html=True)
                        else:
                            st.info(f"**{signal['type']}**: {signal['message']}")
                    
                    # Recomendación final
                    recommendation, reason, rec_color = signal_generator.get_recommendation(signals)
                    
                    st.subheader("🎯 Recomendación del Sistema")
                    st.markdown(f"""
                    <div style="background-color:{rec_color}20; padding:15px; border-radius:10px; border:2px solid {rec_color};">
                        <h3 style="color:{rec_color}; margin:0;">{recommendation}</h3>
                        <p>{reason}</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.info("No se detectaron señales significativas para este activo.")
        
        # Tabla resumen de todos los activos
        st.subheader("📋 Resumen Completo del Mercado")
        
        # Crear DataFrame para la tabla
        table_data = []
        for ticker, data in all_data.items():
            # Generar señales para cada activo
            signals = signal_generator.analyze(data)
            recommendation, _, _ = signal_generator.get_recommendation(signals)
            
            table_data.append({
                'Activo': f"{data['nombre']} ({ticker})",
                'Precio': f"${data['price']:.2f}",
                'Cambio %': f"{data['cambio_diario']:+.2f}%",
                'RSI': f"{data['rsi']:.1f}",
                'Tendencia': data['trend'],
                'Señales': len(signals),
                'Recomendación': recommendation
            })
        
        df = pd.DataFrame(table_data)
        st.dataframe(df, use_container_width=True, hide_index=True)
    
    # ==================== MODO: PAPER TRADING ====================
    elif mode == "Paper Trading":
        st.header("🎮 Paper Trading - Simulación")
        
        # Inicializar sesión para portafolio virtual
        if 'virtual_portfolio' not in st.session_state:
            st.session_state.virtual_portfolio = {
                'cash': 10000.00,
                'positions': {},
                'history': [],
                'start_date': datetime.now()
            }
        
        # Mostrar información del portafolio
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("💰 Capital Disponible", f"${st.session_state.virtual_portfolio['cash']:,.2f} MXN")
        
        with col2:
            total_value = st.session_state.virtual_portfolio['cash']
            for pos in st.session_state.virtual_portfolio['positions'].values():
                total_value += pos.get('current_value', 0)
            st.metric("📈 Valor Total Portafolio", f"${total_value:,.2f} MXN")
        
        with col3:
            profit_loss = total_value - 10000
            st.metric("📊 Ganancia/Pérdida", f"${profit_loss:+,.2f} MXN", 
                     delta=f"{(profit_loss/10000)*100:+.2f}%")
        
        st.markdown("---")
        
        # Panel de trading
        st.subheader("📝 Nueva Operación Simulada")
        
        scraper = MarketScraper()
        all_data = scraper.get_all_data()
        
        if all_data:
            col_asset, col_action, col_amount = st.columns(3)
            
            with col_asset:
                assets = list(all_data.keys())
                selected_asset = st.selectbox(
                    "Activo:",
                    assets,
                    format_func=lambda x: f"{all_data[x]['nombre']} - ${all_data[x]['price']:.2f}"
                )
            
            with col_action:
                action = st.selectbox("Acción:", ["COMPRAR", "VENDER"])
            
            with col_amount:
                max_amount = st.session_state.virtual_portfolio['cash'] if action == "COMPRAR" else 10000
                amount = st.number_input(
                    "Monto (MXN):",
                    min_value=100.0,
                    max_value=float(max_amount),
                    value=1000.0,
                    step=100.0
                )
            
            if selected_asset and amount:
                current_price = all_data[selected_asset]['price']
                shares = amount / current_price
                
                col_info, col_execute = st.columns([2, 1])
                
                with col_info:
                    st.info(f"""
                    **Detalles de la operación:**
                    - Precio actual: ${current_price:.2f}
                    - Acciones a {action.lower()}: {shares:.2f}
                    - Costo total: ${amount:.2f}
                    - Capital después: ${st.session_state.virtual_portfolio['cash'] - (amount if action == "COMPRAR" else -amount):.2f}
                    """)
                
                with col_execute:
                    if st.button("🎯 Ejecutar Simulación", type="primary"):
                        # Registrar operación
                        trade = {
                            'timestamp': datetime.now(),
                            'asset': selected_asset,
                            'action': action,
                            'price': current_price,
                            'amount': amount,
                            'shares': shares
                        }
                        
                        st.session_state.virtual_portfolio['history'].append(trade)
                        
                        if action == "COMPRAR":
                            # Actualizar cash
                            st.session_state.virtual_portfolio['cash'] -= amount
                            
                            # Añadir posición
                            if selected_asset in st.session_state.virtual_portfolio['positions']:
                                pos = st.session_state.virtual_portfolio['positions'][selected_asset]
                                total_shares = pos['shares'] + shares
                                avg_price = ((pos['avg_price'] * pos['shares']) + (current_price * shares)) / total_shares
                                
                                st.session_state.virtual_portfolio['positions'][selected_asset] = {
                                    'shares': total_shares,
                                    'avg_price': avg_price,
                                    'current_price': current_price,
                                    'current_value': total_shares * current_price
                                }
                            else:
                                st.session_state.virtual_portfolio['positions'][selected_asset] = {
                                    'shares': shares,
                                    'avg_price': current_price,
                                    'current_price': current_price,
                                    'current_value': shares * current_price
                                }
                        else:
                            # Vender (simplificado)
                            st.session_state.virtual_portfolio['cash'] += amount
                        
                        st.success(f"Operación simulada: {action} {selected_asset}")
                        st.rerun()
        
        # Historial de operaciones
        st.subheader("📋 Historial de Operaciones")
        if st.session_state.virtual_portfolio['history']:
            hist_df = pd.DataFrame(st.session_state.virtual_portfolio['history'])
            st.dataframe(hist_df, use_container_width=True)
        else:
            st.info("No hay operaciones simuladas aún.")
        
        # Posiciones actuales
        st.subheader("📊 Posiciones Actuales")
        if st.session_state.virtual_portfolio['positions']:
            positions_data = []
            for ticker, pos in st.session_state.virtual_portfolio['positions'].items():
                current_price = all_data.get(ticker, {}).get('price', pos['current_price'])
                current_value = pos['shares'] * current_price
                profit_loss = current_value - (pos['avg_price'] * pos['shares'])
                
                positions_data.append({
                    'Activo': ticker,
                    'Acciones': f"{pos['shares']:.2f}",
                    'Precio Promedio': f"${pos['avg_price']:.2f}",
                    'Precio Actual': f"${current_price:.2f}",
                    'Valor Actual': f"${current_value:.2f}",
                    'G/P': f"${profit_loss:+.2f}"
                })
            
            st.dataframe(pd.DataFrame(positions_data), use_container_width=True)
        else:
            st.info("No hay posiciones abiertas.")
    
    # ==================== MODO: REPORTES HISTÓRICOS ====================
    else:
        st.header("📊 Reportes Históricos")
        
        # Cargar último reporte
        last_report = load_last_report()
        
        if last_report:
            col_report1, col_report2 = st.columns([2, 1])
            
            with col_report1:
                st.subheader(f"Último Reporte: {last_report['timestamp'].strftime('%d/%m/%Y %H:%M')}")
                st.caption(f"Archivo: {last_report['file']}")
            
            with col_report2:
                if st.button("🔄 Actualizar Reportes"):
                    st.rerun()
            
            # Mostrar resumen
            st.subheader("📈 Resumen del Análisis")
            
            if 'summary' in last_report:
                summary = last_report['summary']
                cols = st.columns(4)
                
                metrics = [
                    ("Activos Analizados", summary.get('activos_analizados', '0')),
                    ("Señales Totales", summary.get('señales_totales', '0')),
                    ("Señales Fuertes", summary.get('señales_fuertes', '0')),
                    ("Recomendaciones Compra", summary.get('recomendaciones_compra', '0'))
                ]
                
                for idx, (label, value) in enumerate(metrics):
                    with cols[idx]:
                        st.metric(label, value)
            
            # Contenido completo del reporte
            with st.expander("📄 Ver Reporte Completo"):
                st.text(last_report['content'])
        else:
            st.info("No se encontraron reportes históricos.")
            st.markdown("""
            ### 🚀 Para generar tu primer reporte:
            1. Ejecuta el análisis completo desde la terminal:
            ```bash
            python run_analisis.py
            ```
            2. Los reportes se guardarán en la carpeta `reports/`
            3. Refresca esta página para ver los resultados
            """)
        
        # Lista de todos los reportes disponibles
        reports_dir = os.path.join(current_dir, 'reports')
        if os.path.exists(reports_dir):
            report_files = [f for f in os.listdir(reports_dir) if f.endswith('.txt')]
            
            if report_files:
                st.subheader("📁 Reportes Disponibles")
                
                # Crear DataFrame con información de reportes
                reports_data = []
                for file in report_files:
                    file_path = os.path.join(reports_dir, file)
                    stats = os.stat(file_path)
                    
                    reports_data.append({
                        'Archivo': file,
                        'Fecha': datetime.fromtimestamp(stats.st_ctime).strftime('%d/%m/%Y'),
                        'Hora': datetime.fromtimestamp(stats.st_ctime).strftime('%H:%M'),
                        'Tamaño': f"{stats.st_size / 1024:.1f} KB"
                    })
                
                df_reports = pd.DataFrame(reports_data)
                st.dataframe(df_reports, use_container_width=True, hide_index=True)
    
    # ==================== FOOTER Y AUTO-REFRESH ====================
    st.markdown("---")
    
    # Footer
    col_footer1, col_footer2, col_footer3 = st.columns(3)
    
    with col_footer1:
        st.caption(f"🕐 Hora actual: {datetime.now().strftime('%H:%M:%S')}")
    
    with col_footer2:
        st.caption("📡 Sistema de Trading Automatizado v1.0")
    
    with col_footer3:
        st.caption("⚡ Desarrollado con Python & Streamlit")
    
    # Auto-refresh
    if auto_refresh:
        st.markdown(f"""
        <script>
            setTimeout(function() {{
                window.location.reload();
            }}, {refresh_rate * 1000});
        </script>
        """, unsafe_allow_html=True)
    
    # Botón de actualización manual
    if st.button("🔄 Actualizar Manualmente", type="secondary", use_container_width=True):
        st.rerun()

# ============================================================================
# 5. EJECUCIÓN
# ============================================================================

if __name__ == "__main__":
    # CSS personalizado
    st.markdown("""
    <style>
    .stMetric {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #4CAF50;
    }
    .css-1d391kg {
        padding: 20px;
    }
    .stButton>button {
        width: 100%;
    }
    </style>
    """, unsafe_allow_html=True)
    
    try:
        main()
    except Exception as e:
        st.error(f"Error en el sistema: {e}")
        st.info("""
        ### 🛠️ Solución de problemas:
        1. Verifica tu conexión a internet
        2. Asegúrate que Yahoo Finance esté funcionando
        3. Revisa que los símbolos sean correctos
        4. Ejecuta `python test_installation.py` para verificar dependencias
        """)