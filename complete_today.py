# complete_today.py
import os
from pathlib import Path
import json

def setup_today():
    """Completar configuración para hoy 5-Feb-2026"""
    
    print("="*60)
    print("COMPLETANDO CONFIGURACIÓN - 5 DE FEBRERO 2026")
    print("="*60)
    
    # 1. Configurar .env
    env_content = """# CONFIGURACIÓN TRADING SYSTEM - 5 FEB 2026
# Capital y riesgo
TRADING_CAPITAL=5000
MAX_RISK_PERCENT=2

# Símbolos a seguir
DEFAULT_SYMBOLS=AAPL,MSFT,GOOGL,TSLA,NVDA,AMZN,META

# Configuración análisis
HISTORICAL_DAYS=252
TRAINING_DAYS=60
PREDICTION_DAYS=5

# API Keys (agregar después)
YAHOO_FINANCE_API=
ALPHA_VANTAGE_API=

# Logging
LOG_LEVEL=INFO
LOG_ROTATION=500MB
LOG_RETENTION=10days
"""
    
    with open(".env", "w") as f:
        f.write(env_content)
    print("✓ .env configurado")
    
    # 2. Crear notebook avanzado
    notebook_content = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# 🚀 Análisis de Mercado - Día 1\n",
                    "## Fecha: 5 de Febrero 2026\n",
                    "### Objetivo: Primer análisis con sistema completo"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Setup inicial\n",
                    "import sys\n",
                    "sys.path.append('../src')\n",
                    "\n",
                    "import pandas as pd\n",
                    "import numpy as np\n",
                    "import matplotlib.pyplot as plt\n",
                    "import plotly.graph_objects as go\n",
                    "from datetime import datetime\n",
                    "import warnings\n",
                    "warnings.filterwarnings('ignore')\n",
                    "\n",
                    "print(f'Fecha análisis: {datetime.now().strftime(\"%d-%b-%Y %H:%M\")}')\n",
                    "print('Sistema listo para análisis')"
                ]
            }
        ],
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    notebook_path = Path("notebooks") / "02_analisis_avanzado.ipynb"
    with open(notebook_path, "w", encoding="utf-8") as f:
        json.dump(notebook_content, f, indent=2)
    print("✓ Notebook avanzado creado")
    
    # 3. Crear módulo Black-Scholes
    bs_content = '''"""
Black-Scholes Model - Implementación básica
Fecha: 5-Feb-2026
"""
import numpy as np
from scipy.stats import norm
import pandas as pd

class BlackScholes:
    """Modelo Black-Scholes para valuación de opciones"""
    
    @staticmethod
    def price(S, K, T, r, sigma, option_type="call"):
        """
        Calcular precio de opción
        
        Parameters:
        -----------
        S : float - Precio spot del activo
        K : float - Precio de ejercicio (strike)
        T : float - Tiempo a expiración (en años)
        r : float - Tasa libre de riesgo (anual)
        sigma : float - Volatilidad (anual)
        option_type : str - "call" o "put"
        
        Returns:
        --------
        float - Precio de la opción
        """
        d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
        d2 = d1 - sigma * np.sqrt(T)
        
        if option_type.lower() == "call":
            price = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
        else:  # put
            price = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
        
        return price
    
    @staticmethod
    def greeks(S, K, T, r, sigma, option_type="call"):
        """Calcular griegas de la opción"""
        d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
        d2 = d1 - sigma * np.sqrt(T)
        
        # Delta
        delta = norm.cdf(d1) if option_type == "call" else norm.cdf(d1) - 1
        
        # Gamma (igual para call y put)
        gamma = norm.pdf(d1) / (S * sigma * np.sqrt(T))
        
        # Vega (igual para call y put)
        vega = S * norm.pdf(d1) * np.sqrt(T)
        
        # Theta (por día)
        if option_type == "call":
            theta_call = - (S * norm.pdf(d1) * sigma) / (2 * np.sqrt(T)) - r * K * np.exp(-r * T) * norm.cdf(d2)
            theta = theta_call / 365
        else:
            theta_put = - (S * norm.pdf(d1) * sigma) / (2 * np.sqrt(T)) + r * K * np.exp(-r * T) * norm.cdf(-d2)
            theta = theta_put / 365
        
        # Rho
        rho = K * T * np.exp(-r * T) * norm.cdf(d2) if option_type == "call" else -K * T * np.exp(-r * T) * norm.cdf(-d2)
        
        return {
            "delta": delta,
            "gamma": gamma,
            "vega": vega,
            "theta": theta,  # Por día
            "rho": rho
        }

# Ejemplo de uso
if __name__ == "__main__":
    bs = BlackScholes()
    
    # Parámetros de ejemplo
    S = 100  # Precio spot
    K = 105  # Strike
    T = 0.5  # 6 meses
    r = 0.05  # 5%
    sigma = 0.2  # 20% volatilidad
    
    call_price = bs.price(S, K, T, r, sigma, "call")
    put_price = bs.price(S, K, T, r, sigma, "put")
    
    print(f"=== Black-Scholes Test ====")
    print(f"Spot: ${S}, Strike: ${K}, T: {T} años")
    print(f"Call Price: ${call_price:.2f}")
    print(f"Put Price: ${put_price:.2f}")
    
    greeks = bs.greeks(S, K, T, r, sigma, "call")
    print(f"\\nGriegas Call:")
    for greek, value in greeks.items():
        print(f"  {greek}: {value:.4f}")
'''
    
    bs_path = Path("src") / "models" / "options_models" / "black_scholes.py"
    bs_path.parent.mkdir(parents=True, exist_ok=True)
    bs_path.write_text(bs_content, encoding="utf-8")
    print("✓ Módulo Black-Scholes creado")
    
    # 4. Sistema de logging
    logging_content = '''"""
Sistema de Logging - Trading System
Fecha: 5-Feb-2026
"""
from loguru import logger
import sys
from pathlib import Path

# Configurar logging
def setup_logging():
    """Configurar sistema de logging"""
    
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    # Remover handler por defecto
    logger.remove()
    
    # Console handler
    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level="INFO",
        colorize=True
    )
    
    # File handler
    log_file = log_dir / "trading_{time}.log"
    logger.add(
        log_file,
        rotation="500 MB",
        retention="10 days",
        compression="zip",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level="DEBUG"
    )
    
    logger.info("Sistema de logging configurado")
    return logger

# Logger global
log = setup_logging()

if __name__ == "__main__":
    log.debug("Mensaje debug")
    log.info("Mensaje info")
    log.warning("Mensaje warning")
    log.error("Mensaje error")
    log.success("¡Logging funcionando!")
'''
    
    logging_path = Path("src") / "core" / "logging.py"
    logging_path.write_text(logging_content, encoding="utf-8")
    print("✓ Sistema de logging configurado")
    
    # 5. Inicializar Git
    git_commands = [
        "git init",
        "git add .",
        'git commit -m "Initial commit: Trading System - 5 Feb 2026"',
        "git branch -M main"
    ]
    
    print("\\n✓ Configuración completada")
    print("="*60)
    print("RESUMEN:")
    print("- .env configurado con variables")
    print("- Notebook avanzado listo")
    print("- Black-Scholes implementado")
    print("- Sistema de logging activado")
    print("- Git listo para inicializar")
    print("="*60)
    
    return True

if __name__ == "__main__":
    setup_today()