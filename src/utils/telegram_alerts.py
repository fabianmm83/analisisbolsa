# utils/telegram_alerts.py
import requests
import json
from datetime import datetime

class TelegramAlertSystem:
    def __init__(self, bot_token, chat_id):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.base_url = f"https://api.telegram.org/bot{bot_token}"
        
    def send_message(self, message, parse_mode='Markdown'):
        """Enviar mensaje a Telegram"""
        url = f"{self.base_url}/sendMessage"
        payload = {
            'chat_id': self.chat_id,
            'text': message,
            'parse_mode': parse_mode
        }
        
        try:
            response = requests.post(url, data=payload)
            return response.json()
        except Exception as e:
            print(f"Error enviando mensaje: {e}")
            return None
    
    def send_market_alert(self, ticker, price, change_pct, signal):
        """Enviar alerta de mercado"""
        emoji = "📈" if change_pct > 0 else "📉"
        
        message = f"""
{emoji} *ALERTA MERCADO*
──────────────
*Activo:* {ticker}
*Precio:* ${price:.2f}
*Cambio:* {change_pct:.2f}%
*Señal:* {signal}
*Hora:* {datetime.now().strftime('%H:%M')}
──────────────
        """
        
        return self.send_message(message)
    
    def send_trade_signal(self, ticker, action, price, reason):
        """Enviar señal de trading"""
        emoji = "🟢" if action == "BUY" else "🔴" if action == "SELL" else "🟡"
        
        message = f"""
{emoji} *SEÑAL DE TRADING*
──────────────
*Acción:* {action}
*Activo:* {ticker}
*Precio:* ${price:.2f}
*Razón:* {reason}
*Confianza:* Media
*Hora:* {datetime.now().strftime('%H:%M')}
──────────────
        """
        
        return self.send_message(message)

# CONFIGURACIÓN RÁPIDA:
"""
1. Buscar @BotFather en Telegram
2. /newbot → Elegir nombre
3. Copiar token
4. Buscar @getidsbot para obtener tu chat_id
5. Configurar:
   bot = TelegramAlertSystem("TOKEN", "CHAT_ID")
"""

# Ejemplo de uso:
# bot.send_market_alert("ALSEA.MX", 53.40, 1.20, "ROMpió resistencia")