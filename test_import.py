# test_import.py - PONLO EN LA RAIZ
import sys
import os

print("🧪 TEST DE IMPORTACIÓN DE MÓDULOS")
print("=" * 50)

# 1. Verificar estructura
current_dir = os.getcwd()
print(f"📁 Directorio actual: {current_dir}")
print(f"📁 Contenido:")
for item in os.listdir(current_dir):
    if os.path.isdir(item):
        print(f"   📂 {item}/")
    else:
        print(f"   📄 {item}")

# 2. Verificar carpeta src
src_path = os.path.join(current_dir, 'src')
print(f"\n🔍 Verificando {src_path}...")
if os.path.exists(src_path):
    print("✅ Carpeta src/ existe")
    print(f"📁 Contenido de src/:")
    for item in os.listdir(src_path):
        item_path = os.path.join(src_path, item)
        if os.path.isdir(item_path):
            print(f"   📂 {item}/")
            # Mostrar contenido de subcarpetas
            try:
                sub_items = os.listdir(item_path)
                for sub in sub_items:
                    print(f"      📄 {sub}")
            except:
                pass
        else:
            print(f"   📄 {item}")
else:
    print("❌ Carpeta src/ NO existe")

# 3. Agregar al path y probar import
print(f"\n🔄 Agregando {src_path} al PYTHONPATH...")
if src_path not in sys.path:
    sys.path.insert(0, src_path)
    print(f"✅ Path agregado: {src_path}")

# 4. Intentar importar
print("\n📦 Intentando importar módulos...")
try:
    import strategies.basic_signals
    print("✅ strategies.basic_signals importado")
except ImportError as e:
    print(f"❌ Error importando strategies: {e}")

try:
    import data_collection.advanced_scraper
    print("✅ data_collection.advanced_scraper importado")
except ImportError as e:
    print(f"❌ Error importando data_collection: {e}")

# 5. Verificar archivos específicos
print("\n🔎 Verificando archivos específicos...")
basic_signals_path = os.path.join(src_path, 'strategies', 'basic_signals.py')
scraper_path = os.path.join(src_path, 'data_collection', 'advanced_scraper.py')

for name, path in [('basic_signals.py', basic_signals_path), 
                    ('advanced_scraper.py', scraper_path)]:
    if os.path.exists(path):
        print(f"✅ {name} encontrado en: {path}")
    else:
        print(f"❌ {name} NO encontrado")

print("\n" + "=" * 50)
print("🧪 TEST COMPLETADO")