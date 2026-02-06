"""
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
