import pandas as pd
import pdfplumber
import tabula
from dbfread import DBF
import os

print("="*60)
print("ANÁLISIS CON DOCKER - Seguridad Alimentaria Colombia")
print("="*60)

# PDF
if os.path.exists("WFP_Colombia_2024.pdf"):
    with pdfplumber.open("WFP_Colombia_2024.pdf") as pdf:
        print(f"✓ PDF: {len(pdf.pages)} páginas")
    
    tablas = tabula.read_pdf("WFP_Colombia_2024.pdf", pages='all', multiple_tables=True, silent=True)
    print(f"✓ Tabula: {len(tablas)} tablas extraídas")
    
    for i, df in enumerate(tablas[:5]):
        df.to_csv(f"resultados/tabla_wfp_{i+1}.csv", index=False)
    print("✓ Primeras 5 tablas guardadas en resultados/")

# DBF
if os.path.exists("datos_dane"):
    for f in os.listdir("datos_dane"):
        if f.lower().endswith('.dbf'):
            try:
                table = DBF(f"datos_dane/{f}", encoding='latin-1')
                df = pd.DataFrame(iter(table))
                print(f"✓ {f}: {len(df):,} registros")
            except Exception as e:
                print(f"✗ {f}: {e}")

print("\n✓ ANÁLISIS COMPLETADO")
