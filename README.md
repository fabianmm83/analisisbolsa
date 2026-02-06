# Trading System Project 
 
Para comenzar: pip install -r requirements.txt 
# Crear README.md con markdown básico
echo "# 📈 AnalisisBolsa - Sistema de Trading Automatizado

## 🎯 Objetivo
Sistema automatizado para análisis y trading del mercado mexicano, con objetivo de crecimiento sistemático de portafolio.

## 🚀 Características

### ✅ Funcionalidades Implementadas
- Monitoreo automático de 5+ acciones mexicanas
- Dashboard interactivo con Streamlit
- Generación de señales basadas en RSI y tendencias
- Paper trading integrado
- Reportes automáticos diarios

### 📊 Activos Monitoreados
- ALSEA.MX (Grupo Alsea)
- BIMBOA.MX (Grupo Bimbo) 
- NAFTRAC.MX (ETF IPC Mexicano)
- WALMEX.MX (Walmart México)
- GFNORTEO.MX (Grupo Financiero)

## 🔧 Instalación Rápida

### 1. Clonar repositorio
\`\`\`bash
git clone https://github.com/fabianmm83/analisisbolsa.git
cd analisisbolsa
\`\`\`

### 2. Configurar entorno
\`\`\`bash
# Crear entorno virtual
python -m venv .venv

# Activar (Windows)
.venv\\Scripts\\activate

# Instalar dependencias
pip install -r requirements.txt
\`\`\`

### 3. Ejecutar sistema
\`\`\`bash
# Opción 1: Análisis completo
python run_analisis.py

# Opción 2: Dashboard
streamlit run dashboard.py

# Opción 3: Sistema unificado
python run_sistema.py
\`\`\`

## 📁 Estructura Principal
\`\`\`
analisisbolsa/
├── dashboard.py              # Dashboard principal
├── dashboard_integrado.py    # Dashboard avanzado
├── run_analisis.py           # Sistema de análisis
├── run_sistema.py            # Menú unificado
├── init_project.py           # Configuración inicial
├── requirements.txt          # Dependencias
├── src/                      # Código fuente
├── reports/                  # Reportes generados
└── README.md                 # Este archivo
\`\`\`

## 🎮 Uso Básico

### Monitoreo de Mercado
\`\`\`bash
# Ejecutar análisis diario
python run_analisis.py
\`\`\`

### Dashboard Interactivo
\`\`\`bash
# Iniciar interfaz web
streamlit run dashboard.py
# Abre: http://localhost:8501
\`\`\`

### Paper Trading
- Capital virtual: $10,000 MXN
- Practica sin riesgo real
- Registra operaciones simuladas

## 📈 Estrategia Actual
- **Horario**: 8:30 AM - 3:00 PM (mercado MX)
- **Señal Compra**: RSI < 35 + Tendencia alcista
- **Señal Venta**: RSI > 65 o Ganancia > 8%
- **Gestión Riesgo**: Máximo 20% por operación

## 🔗 Enlaces
- **Dashboard**: http://localhost:8501
- **Reportes**: Carpeta \`reports/\`
- **Documentación**: En desarrollo

## 📞 Contacto
- GitHub: [@fabianmm83](https://github.com/fabianmm83)
- Proyecto activo en desarrollo

---
**⚠️ Nota**: Sistema en fase de desarrollo. Paper trading recomendado antes de usar capital real.
" > README.md