"""
SCRIPT DE INICIALIZACIÓN CORREGIDO
"""
import sys
import os
import subprocess
from pathlib import Path

def print_step(step):
    print(f"\n{'='*60}")
    print(f" {step}")
    print(f"{'='*60}")

def run_command(cmd, check=True):
    """Ejecutar comando y mostrar output"""
    print(f"\n>>> {cmd}")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(f"STDERR: {result.stderr}")
        
        if check and result.returncode != 0:
            print(f"✗ Comando falló con código {result.returncode}")
            return False
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def main():
    print("INICIALIZACIÓN DEL SISTEMA DE TRADING")
    print(f"Directorio: {os.getcwd()}")
    
    # 1. VERIFICAR PYTHON
    print_step("1. VERIFICANDO PYTHON")
    run_command("python --version")
    
    # 2. CREAR/MODIFICAR ENTORNO VIRTUAL
    print_step("2. CONFIGURANDO ENTORNO VIRTUAL")
    
    venv_path = Path(".venv")
    if not venv_path.exists():
        print("Creando entorno virtual...")
        run_command("python -m venv .venv")
    else:
        print("✓ Entorno virtual ya existe")
    
    # 3. ACTIVAR ENTORNO (en Windows)
    print_step("3. ACTIVANDO ENTORNO")
    
    # Determinar si estamos en entorno virtual
    if sys.prefix == sys.base_prefix:
        print("No estás en un entorno virtual. Actívalo manualmente:")
        print("  .venv\\Scripts\\activate")
        print("\nPor ahora continuamos sin activación...")
    
    # 4. INSTALAR DEPENDENCIAS
    print_step("4. INSTALANDO DEPENDENCIAS")
    
    # Primero actualizar pip
    run_command("python -m pip install --upgrade pip")
    
    # Instalar dependencias básicas
    dependencies = [
        "pandas",
        "numpy", 
        "yfinance",
        "matplotlib",
        "jupyter",
        "scikit-learn",
        "python-dotenv",
        "plotly"
    ]
    
    for dep in dependencies:
        run_command(f"pip install {dep}")
    
    # 5. VERIFICAR INSTALACIONES
    print_step("5. VERIFICANDO INSTALACIONES")
    run_command("pip list")
    
    # 6. CREAR ARCHIVOS FALTANTES
    print_step("6. CREANDO ARCHIVOS FALTANTES")
    
    # Crear .env si no existe
    env_example = Path(".env.example")
    env_file = Path(".env")
    
    if env_example.exists() and not env_file.exists():
        print("Creando archivo .env desde .env.example")
        env_example.rename(".env")
    
    # Crear estructura básica de src si falta
    src_folders = [
        "src/core",
        "src/data/collectors", 
        "src/data/processors",
        "src/data/storage",
        "src/models",
        "src/utils"
    ]
    
    for folder in src_folders:
        Path(folder).mkdir(parents=True, exist_ok=True)
    
    # 7. CREAR ARCHIVOS PYTHON BÁSICOS
    print_step("7. CREANDO ARCHIVOS BÁSICOS")
    
    # Archivo de prueba
    test_file = Path("test_installation.py")
    test_content = """
import sys
print(f"Python: {sys.version}")

try:
    import pandas as pd
    print("✓ pandas instalado")
except ImportError as e:
    print(f"✗ pandas error: {e}")

try:
    import yfinance as yf
    print("✓ yfinance instalado")
    
    # Probar descarga
    data = yf.download("AAPL", period="7d")
    print(f"✓ Datos descargados: {data.shape}")
except ImportError as e:
    print(f"✗ yfinance error: {e}")
except Exception as e:
    print(f"✗ Error descargando datos: {e}")
"""
    
    test_file.write_text(test_content, encoding="utf-8")
    
    # 8. PROBAR TODO
    print_step("8. PROBANDO INSTALACIÓN")
    run_command("python test_installation.py")
    
    # 9. MENSAJE FINAL
    print_step("¡INSTALACIÓN COMPLETADA!")
    
    print("\n" + "="*60)
    print("RESUMEN:")
    print("="*60)
    print("\nTu entorno está listo para:")
    print("1. Análisis de datos con pandas/yfinance")
    print("2. Visualización con matplotlib/plotly")
    print("3. Machine Learning con scikit-learn")
    print("4. Notebooks con Jupyter")
    
    print("\nCOMANDOS PARA COMENZAR:")
    print("  # Activar entorno (si no lo está):")
    print("  .venv\\Scripts\\activate")
    print("\n  # Probar sistema:")
    print("  python test_installation.py")
    print("\n  # Iniciar Jupyter:")
    print("  jupyter notebook notebooks\\")
    print("\n  # Abrir VS Code:")
    print("  code .")
    
    print("\n" + "="*60)
    print("¡COMENCEMOS A PROGRAMAR!")
    print("="*60)

if __name__ == "__main__":
    try:
        main()
        input("\nPresiona Enter para salir...")
    except KeyboardInterrupt:
        print("\n\nInterrumpido por el usuario")
    except Exception as e:
        print(f"\n✗ Error crítico: {e}")
        input("\nPresiona Enter para salir...")