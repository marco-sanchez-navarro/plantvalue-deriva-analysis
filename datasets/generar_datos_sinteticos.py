"""
Generación dataset sintético transmisores industriales
Simula 6 meses datos SCADA con patrones deriva realistas
"""

import pandas as pd
import numpy as np
from datetime import datetime

# Configuración reproducibilidad
np.random.seed(42)

# Parámetros temporales
fecha_inicio = datetime(2025, 5, 1)
fecha_fin = datetime(2025, 11, 1)
freq_minutos = 1

# Generar timestamps
print("Generando timestamps...")
fechas = pd.date_range(fecha_inicio, fecha_fin, freq=f'{freq_minutos}min')
print(f"Total registros por tag: {len(fechas):,}")

datos = []

# --- TRANSMISOR 1: PT-101 (Presión reactor) ---
# Simula deriva descendente gradual (sensor degradándose)
print("\nGenerando PT-101 (presión con deriva descendente)...")
base_pt = 4.50  # bar
deriva_pt_por_hora = -0.000289  # -0.15 bar en 6 meses

for idx, fecha in enumerate(fechas):
    deriva = deriva_pt_por_hora * (idx / 60)
    ruido = np.random.normal(0, 0.02)
    valor = base_pt + deriva + ruido
    
    datos.append({
        'timestamp': fecha,
        'tag': 'PT-101',
        'value': round(valor, 3),
        'unit': 'bar'
    })

# --- TRANSMISOR 2: TT-205 (Temperatura columna) ---
# Simula operación estable con patrón ciclo diario
print("Generando TT-205 (temperatura estable con ciclo diario)...")
base_tt = 85.0  # °C

for idx, fecha in enumerate(fechas):
    # Ciclo diario (efecto temperatura ambiente día/noche)
    ciclo_diario = 3 * np.sin(fecha.hour * np.pi / 12)
    ruido = np.random.normal(0, 1.2)
    valor = base_tt + ciclo_diario + ruido
    
    datos.append({
        'timestamp': fecha,
        'tag': 'TT-205',
        'value': round(valor, 2),
        'unit': '°C'
    })

# --- TRANSMISOR 3: FT-310 (Flujo línea) ---
# Simula cambio operacional abrupto mitad periodo
print("Generando FT-310 (flujo con cambio operacional agosto)...")
base_ft = 150.0  # m³/h
fecha_cambio = datetime(2025, 8, 1)

for idx, fecha in enumerate(fechas):
    if fecha < fecha_cambio:
        base = base_ft
    else:
        # Reducción flujo operacional agosto
        base = base_ft - 12
    
    ruido = np.random.normal(0, 4)
    valor = base + ruido
    
    datos.append({
        'timestamp': fecha,
        'tag': 'FT-310',
        'value': round(valor, 1),
        'unit': 'm³/h'
    })

# Crear DataFrame
print("\nCreando DataFrame...")
df = pd.DataFrame(datos)

# Exportar CSV
print("Exportando CSV...")
df.to_csv('transmisores_6m.csv', index=False)

# Resumen
print("\n" + "="*70)
print("DATASET GENERADO EXITOSAMENTE")
print("="*70)
print(f"\nArchivo: transmisores_6m.csv")
print(f"Registros totales: {len(df):,}")
print(f"Tamaño archivo: ~{len(df) * 50 / 1024 / 1024:.1f} MB")
print(f"\nPeriodo: {df['timestamp'].min()} a {df['timestamp'].max()}")
print(f"Duración: {(df['timestamp'].max() - df['timestamp'].min()).days} días")

print(f"\nDistribución registros por tag:")
print(df['tag'].value_counts())

print("\n" + "="*70)
print("CARACTERÍSTICAS DATOS:")
print("="*70)
print("\nPT-101: Deriva descendente -3.2% (calibración urgente)")
print("TT-205: Estable con patrón horario (operación normal)")
print("FT-310: Cambio operacional agosto -8% (investigar causa)")
print("\n" + "="*70)
print("\n✓ Dataset listo para análisis")
