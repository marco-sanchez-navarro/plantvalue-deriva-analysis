# Análisis Deriva Instrumental - Optimización Calibración

**Estado:** En desarrollo - Octubre 2025

Detección deriva transmisores críticos mediante análisis series temporales para optimización calendario mantenimiento predictivo.

## Objetivo

Aplicar análisis estadístico a datos históricos SCADA para:
- Detectar deriva instrumental progresiva
- Optimizar calendario calibración (predictivo vs preventivo)
- Reducir costes mantenimiento innecesario

## Metodología

Análisis estadístico series temporales 6 meses datos SCADA:

1. **Media móvil:** Filtrado ruido proceso (ventana 30 días)
2. **Regresión lineal:** Detección tendencia deriva sostenida
3. **Comparación periodos:** Cambios distribución temporal
4. **Variabilidad:** Análisis estabilidad operacional

## Dataset

**NOTA:** Dataset sintético para desarrollo metodología. Aplicación datos reales PlantValue en fase posterior.

- **Periodo:** 6 meses (Mayo - Octubre 2025)
- **Transmisores:** 3 críticos (presión, temperatura, flujo)
- **Registros:** ~795.000
- **Patrones:** Deriva gradual, operación estable, cambio operacional

## Stack Técnico

- Python 3.11
- Pandas / NumPy / SciPy
- Jupyter Notebook
- Matplotlib / Seaborn

## Estructura Proyecto
```
plantvalue_analisis/
├── notebooks/
│   └── analisis_deriva_transmisores.ipynb
├── datasets/
│   ├── transmisores_6m.csv (no incluido repo)
│   └── generar_datos_sinteticos.py
├── resultados/
│   └── (gráficos generados durante análisis)
├── README.md
└── .gitignore
```

## Impacto Esperado

- Reducción 20-30% calibraciones innecesarias
- Detección proactiva fallos pre-sintomáticos
- ROI estimado: 5.000-10.000€/año (50-100 transmisores)

## Próximos Pasos

- Completar análisis datos sintéticos
- Aplicar metodología datos reales PlantValue
- Desarrollar modelo ML predicción deriva

---

**Marco Sánchez**  
Líder Instrumentación Industrial  
marco@marcosanchez.es  
[LinkedIn](https://linkedin.com/in/marco-sanchez-navarro) | [GitHub](https://github.com/marco-sanchez-navarro)
