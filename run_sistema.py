# run_sistema.py - Ejecuta todo el sistema
import sys
import os
import subprocess
import time
from datetime import datetime
from pathlib import Path

def print_header(text):
    print("\n" + "="*60)
    print(f" {text}")
    print("="*60)

def run_analysis():
    """Ejecutar análisis de mercado"""
    print_header("📊 EJECUTANDO ANÁLISIS DE MERCADO")
    
    try:
        import run_analisis
        print("✅ Análisis ejecutado exitosamente")
        return True
    except Exception as e:
        print(f"❌ Error ejecutando análisis: {e}")
        return False

def run_dashboard():
    """Ejecutar dashboard Streamlit"""
    print_header("🚀 INICIANDO DASHBOARD")
    
    try:
        # Verificar que streamlit esté instalado
        import streamlit
        
        print("Dashboard disponible en: http://localhost:8501")
        print("Presiona Ctrl+C para detener el dashboard")
        
        # Ejecutar streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "dashboard_integrado.py"])
        return True
        
    except ImportError:
        print("❌ Streamlit no está instalado. Instálalo con:")
        print("   pip install streamlit")
        return False
    except KeyboardInterrupt:
        print("\n⏹️  Dashboard detenido por el usuario")
        return True
    except Exception as e:
        print(f"❌ Error iniciando dashboard: {e}")
        return False

def check_dependencies():
    """Verificar dependencias"""
    print_header("🔍 VERIFICANDO DEPENDENCIAS")
    
    dependencies = {
        'pandas': 'Análisis de datos',
        'yfinance': 'Datos de mercado',
        'numpy': 'Cálculos numéricos',
        'plotly': 'Gráficos interactivos',
        'streamlit': 'Dashboard web'
    }
    
    all_ok = True
    
    for package, description in dependencies.items():
        try:
            __import__(package)
            print(f"✅ {package}: {description}")
        except ImportError:
            print(f"❌ {package}: FALTANTE - {description}")
            all_ok = False
    
    return all_ok

def main():
    """Función principal"""
    print("🚀 SISTEMA DE TRADING AUTOMATIZADO - MENÚ PRINCIPAL")
    print(f"📅 {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    
    while True:
        print("\n" + "="*60)
        print("MENÚ DE OPCIONES:")
        print("="*60)
        print("1. 📊 Ejecutar análisis de mercado (run_analisis.py)")
        print("2. 🚀 Iniciar dashboard interactivo")
        print("3. 🔍 Verificar dependencias del sistema")
        print("4. 📁 Ver reportes generados")
        print("5. 🛠️  Ejecutar init_project.py (configuración)")
        print("6. 📈 Ejecutar todo: Análisis + Dashboard")
        print("7. 🚪 Salir")
        print("="*60)
        
        choice = input("\nSelecciona una opción (1-7): ").strip()
        
        if choice == "1":
            run_analysis()
            input("\nPresiona Enter para continuar...")
            
        elif choice == "2":
            run_dashboard()
            input("\nPresiona Enter para continuar...")
            
        elif choice == "3":
            check_dependencies()
            input("\nPresiona Enter para continuar...")
            
        elif choice == "4":
            print_header("📁 REPORTES DISPONIBLES")
            reports_dir = Path("reports")
            
            if reports_dir.exists():
                reports = list(reports_dir.glob("*.txt"))
                if reports:
                    for report in reports:
                        stats = report.stat()
                        print(f"📄 {report.name}")
                        print(f"   📅 {datetime.fromtimestamp(stats.st_ctime).strftime('%d/%m/%Y %H:%M')}")
                        print(f"   📏 {stats.st_size / 1024:.1f} KB")
                        print()
                else:
                    print("No hay reportes disponibles.")
            else:
                print("La carpeta 'reports' no existe.")
            
            input("\nPresiona Enter para continuar...")
            
        elif choice == "5":
            print_header("🛠️  EJECUTANDO INIT_PROJECT.PY")
            
            try:
                import init_project
                print("✅ Configuración completada")
            except Exception as e:
                print(f"❌ Error: {e}")
            
            input("\nPresiona Enter para continuar...")
            
        elif choice == "6":
            print_header("🚀 EJECUTANDO SISTEMA COMPLETO")
            
            # Ejecutar análisis primero
            if run_analysis():
                print("\n✅ Análisis completado. Iniciando dashboard en 3 segundos...")
                time.sleep(3)
                run_dashboard()
            else:
                print("❌ No se pudo ejecutar el análisis. Revisa los errores.")
            
        elif choice == "7":
            print("\n👋 ¡Hasta luego!")
            break
            
        else:
            print("❌ Opción inválida. Intenta de nuevo.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️  Sistema interrumpido por el usuario")
    except Exception as e:
        print(f"\n💥 Error crítico: {e}")