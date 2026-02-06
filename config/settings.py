# config/settings.py - Configuración centralizada
import os
from pathlib import Path

# Rutas base
BASE_DIR = Path(__file__).parent.parent
SRC_DIR = BASE_DIR / "src"
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = BASE_DIR / "logs"

# Crear directorios si no existen
for directory in [DATA_DIR, REPORTS_DIR, LOGS_DIR]:
    directory.mkdir(exist_ok=True)

# Configuración de mercado
MARKET_CONFIG = {
    'symbols_mx': {
        'ALSEA.MX': 'Grupo Alsea',
        'BIMBOA.MX': 'Grupo Bimbo', 
        'NAFTRAC.MX': 'ETF Naftrac',
        'WALMEX.MX': 'Walmart México',
        'GFNORTEO.MX': 'Grupo Financiero',
        'PE&OLES.MX': 'Peñoles',
        'AC.MX': 'Arca Continental',
        'OMAB.MX': 'OMA'
    },
    'symbols_us': {
        'AAPL': 'Apple Inc.',
        'MSFT': 'Microsoft',
        'GOOGL': 'Alphabet',
        'TSLA': 'Tesla',
        'NVDA': 'NVIDIA',
        'AMZN': 'Amazon',
        'META': 'Meta Platforms'
    }
}

# Configuración de análisis
ANALYSIS_CONFIG = {
    'rsi_overbought': 70,
    'rsi_oversold': 30,
    'sma_period_short': 20,
    'sma_period_long': 50,
    'volatility_threshold': 40,  # porcentaje
    'volume_threshold': 1000000  # acciones
}

# Configuración de trading
TRADING_CONFIG = {
    'paper_trading': {
        'initial_capital': 10000.00,
        'max_position_size': 0.2,  # 20% del capital
        'stop_loss': 0.05,  # 5%
        'take_profit': 0.08  # 8%
    },
    'real_trading': {
        'enabled': False,
        'broker': 'GBM+',
        'min_capital': 5000.00
    }
}

# Configuración del dashboard
DASHBOARD_CONFIG = {
    'auto_refresh': True,
    'refresh_interval': 60,  # segundos
    'theme': 'dark',
    'default_mode': 'realtime'
}

# Configuración de alertas
ALERTS_CONFIG = {
    'enabled': False,
    'telegram_bot_token': os.getenv('TELEGRAM_BOT_TOKEN', ''),
    'telegram_chat_id': os.getenv('TELEGRAM_CHAT_ID', ''),
    'email_enabled': False,
    'email_from': os.getenv('EMAIL_FROM', ''),
    'email_password': os.getenv('EMAIL_PASSWORD', '')
}