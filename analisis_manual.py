import pandas as pd

print("="*50)
print("INTENTO DE ANÁLISIS SIN DOCKER")
print("="*50)

# Intentar pdfplumber
try:
    import pdfplumber
    print("✓ pdfplumber importado")
    with pdfplumber.open("WFP_Colombia_2024.pdf") as pdf:
        print(f"  PDF tiene {len(pdf.pages)} páginas")
except ImportError:
    print("✗ pdfplumber no instalado")
except Exception as e:
    print(f"✗ Error: {e}")

# Intentar tabula
try:
    import tabula
    print("✓ tabula-py importado")
    tables = tabula.read_pdf("WFP_Colombia_2024.pdf", pages="1")
    print(f"  Encontradas {len(tables)} tablas")
except ImportError:
    print("✗ tabula-py no instalado")
except Exception as e:
    print(f"✗ Error tabula (¿Java instalado?): {e}")

# Intentar DBF
try:
    from dbfread import DBF
    import os
    print("✓ dbfread importado")
    if os.path.exists("datos_dane"):
        for f in os.listdir("datos_dane"):
            if f.endswith('.dbf'):
                table = DBF(f"datos_dane/{f}", encoding='latin-1')
                df = pd.DataFrame(iter(table))
                print(f"  {f}: {len(df)} registros")
except Exception as e:
    print(f"✗ Error DBF: {e}")

print("\n¿Funcionó todo? Compare con sus compañeros.")
