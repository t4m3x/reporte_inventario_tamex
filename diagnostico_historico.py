import pandas as pd
from pathlib import Path
import datetime
import os

# RUTAS
ARCHIVO_VALOR_INVENTARIO = r"C:\Users\USRCPLA104\Desktop\automatizacion_python\veriones_git\valor_inventario\Valor de inventario prueba.xlsx"
FILE_INVENTARIO = r"\\192.168.1.195\odbc_dir\Planeacion\Inventario " + datetime.datetime.now().strftime("%Y%m%d") + ".xlsx"

HOJA_ANALISIS_GENERAL = "Analisis General"
HOJA_HISTORICO = "Historico Categoria"


def normalizar(x):
    """Normaliza: convierte a texto, recorta y pone mayúsculas."""
    return str(x).strip().upper()


print("\n============================================")
print(" 1) LEYENDO ARCHIVOS")
print("============================================\n")

# Leer inventario
try:
    df_inv = pd.read_excel(FILE_INVENTARIO)
    print(f"✔ Inventario cargado: {len(df_inv)} filas, {len(df_inv.columns)} columnas\n")
except Exception as e:
    print(f"❌ Error cargando Inventario: {e}\n")
    df_inv = None

# Leer archivo Valor de inventario prueba → Analisis General
try:
    df_ag = pd.read_excel(ARCHIVO_VALOR_INVENTARIO, sheet_name=HOJA_ANALISIS_GENERAL)
    print(f"✔ Analisis General cargado: {len(df_ag)} filas\n")
except Exception as e:
    print(f"❌ Error cargando Analisis General: {e}")
    df_ag = None

# Leer Historico Categoria
try:
    df_hist = pd.read_excel(ARCHIVO_VALOR_INVENTARIO, sheet_name=HOJA_HISTORICO)
    print(f"✔ Historico Categoria cargado: {len(df_hist)} filas, {len(df_hist.columns)} columnas\n")
except Exception as e:
    print(f"❌ Error cargando Historico Categoria: {e}")
    df_hist = None


print("\n============================================")
print(" 2) ANALISIS DE ALMACENES")
print("============================================\n")

if df_inv is not None:
    inv_alm = df_inv["Almacen"].astype(str)
    inv_alm_norm = inv_alm.apply(normalizar)

    print("Almacenes en INVENTARIO (originales):")
    print(inv_alm.drop_duplicates().sort_values().tolist())
    print("\nAlmacenes en INVENTARIO (normalizados):")
    print(inv_alm_norm.drop_duplicates().sort_values().tolist())
else:
    print("No se pudo leer Inventario.")

print("\n--------------------------------------------")

if df_ag is not None:
    ag_alm = df_ag["Almacen"].astype(str)
    ag_alm_norm = ag_alm.apply(normalizar)

    print("Almacenes en ANALISIS GENERAL (originales):")
    print(ag_alm.drop_duplicates().sort_values().tolist())
    print("\nAlmacenes en ANALISIS GENERAL (normalizados):")
    print(ag_alm_norm.drop_duplicates().sort_values().tolist())
else:
    print("No se pudo leer Analisis General.")


print("\n--------------------------------------------")
print("DIFERENCIAS ENTRE LISTAS NORMALIZADAS:\n")

if df_inv is not None and df_ag is not None:
    inv_set = set(inv_alm_norm.unique())
    ag_set = set(ag_alm_norm.unique())

    print("→ Almacenes en INVENTARIO pero NO en Analisis General:")
    print(sorted(list(inv_set - ag_set)))

    print("\n→ Almacenes en Analisis General pero NO en Inventario:")
    print(sorted(list(ag_set - inv_set)))


print("\n============================================")
print(" 3) ANALISIS DE CATEGORIAS")
print("============================================\n")

if df_inv is not None:
    inv_cat = df_inv["Categoria"].astype(str)
    inv_cat_norm = inv_cat.apply(normalizar)

    print("Categorías en INVENTARIO (normalizadas):")
    print(sorted(inv_cat_norm.drop_duplicates().tolist()))

if df_hist is not None:
    hist_cat = df_hist["Categoria"].astype(str)
    hist_cat_norm = hist_cat.apply(normalizar)

    print("\nCategorías en HISTORICO (normalizadas):")
    print(sorted(hist_cat_norm.drop_duplicates().tolist()))

if df_inv is not None and df_hist is not None:
    print("\n→ Categorías en INVENTARIO pero NO en HISTORICO:")
    print(sorted(list(set(inv_cat_norm) - set(hist_cat_norm))))

    print("\n→ Categorías en HISTORICO pero NO en INVENTARIO:")
    print(sorted(list(set(hist_cat_norm) - set(inv_cat_norm))))


print("\n============================================")
print(" 4) VERIFICACIÓN DE ENCABEZADOS EN HISTORICO")
print("============================================\n")

if df_hist is not None:
    print("Encabezados actuales de Historico Categoria:")
    print(df_hist.columns.tolist())

    print("\nColumna de fecha esperada (hoy):")
    fecha_hoy = datetime.datetime.now().strftime("%d/%m/%Y")
    print(f"→ {fecha_hoy}")

    if fecha_hoy in df_hist.columns:
        print("\n✔ La columna de fecha de hoy YA existe.")
    else:
        print("\n✖ La columna de fecha de hoy NO existe (el script no la insertó bien).")

print("\n============================================")
print(" 5) FIN DEL DIAGNÓSTICO")
print("============================================\n")
