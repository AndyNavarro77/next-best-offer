# 🎯 Next Best Offer — Motor de Recomendación Híbrido

> **Sistema de recomendación end-to-end construido sobre 92.000+ clientes de Olist — combinando Filtrado Colaborativo, Filtrado Basado en Contenido y Reglas de Negocio para entregar recomendaciones personalizadas con 88% de precisión y $1,6M en incremento de revenue proyectado anual.**

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange?logo=scikitlearn)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?logo=mysql)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)
![Status](https://img.shields.io/badge/Estado-Completo-brightgreen)

---

## 🧠 El Problema de Negocio

El 97% de los clientes de Olist nunca vuelve después de su primera compra.

La plataforma no tenía ningún mecanismo para conectar lo que los clientes compraron con lo que deberían recibir como oferta siguiente. Las campañas de marketing eran masivas e indiferenciadas, todos los clientes recibían el mismo mensaje, y la tasa de recompra se mantenía en 3% — muy por debajo de los benchmarks de la industria.

> *Sin un motor de recomendación, Olist dejaba revenue sobre la mesa con cada orden procesada.*

**La pregunta central:** Dado el historial de compras, el segmento y el perfil de comportamiento de un cliente — ¿cuál es la mejor categoría para ofrecerle a continuación?

---

## ✅ La Solución

Un motor de recomendación híbrido que combina tres señales complementarias:

- **Filtrado Colaborativo (SVD)** — aprende de los patrones de comportamiento de 92K clientes para encontrar usuarios con gustos similares
- **Filtrado Basado en Contenido** — recomienda categorías con características similares a las que el cliente ya compró
- **Capa de Reglas de Negocio** — aplica lógica específica por segmento (Champions reciben cross-sell premium, Nuevos Clientes reciben categorías accesibles y bien valoradas, At Risk reciben ofertas de win-back en sus categorías principales)

> *De 108K transacciones brutas a 460.395 recomendaciones personalizadas — una por cliente por canal.*

---

## 📐 Arquitectura

```
┌─────────────────────┐    ┌──────────────────────┐    ┌─────────────────────┐
│   Dataset Olist     │───▶│  Pipeline Python     │───▶│     MySQL DB        │
│  108K transacciones │    │  EDA · RFM · Modelos │    │  recomendaciones    │
│  92K clientes       │    │  SVD · CB · Híbrido  │    │  segmentos · KPIs   │
│  71 categorías      │    └──────────────────────┘    └──────────┬──────────┘
└─────────────────────┘                                            │
┌──────────────▼──────────────┐
│      Dashboard Power BI      │
│  Resumen por Segmento        │
│  Oportunidad de Revenue      │
│  Performance del Modelo      │
└─────────────────────────────┘
```
---

## 🔄 Pipeline — Paso a Paso

| Paso | Acción | Tecnología | Valor de Negocio |
|---|---|---|---|
| 1 | Carga y join de 6 tablas Olist en vista maestra | Python · pandas | Vista unificada cliente + producto + review |
| 2 | EDA: comportamiento de compra, tasas de recompra, co-compras | Python · seaborn | Identificar el problema del 97% one-time buyer |
| 3 | Segmentación RFM — 7 segmentos de clientes | Python · pandas | Capa estratégica de targeting |
| 4 | Filtrado Colaborativo SVD (20 factores latentes) | scikit-learn | Precision@3: 89,8% · Lift 21x vs random |
| 5 | Filtrado Basado en Contenido (similitud coseno) | scikit-learn | Similitud de categorías para clientes sin historial |
| 6 | Scoring de Reglas de Negocio por segmento RFM | Python · pandas | Capa estratégica sobre el ML puro |
| 7 | Ensemble Híbrido ponderado (CF-first approach) | Python · numpy | Precision@3: 88,1% · robusto en todos los segmentos |
| 8 | Evaluación: Precision@K, Lift, CF agreement rate | Python · pandas | Validación honesta del modelo |
| 9 | Proyección de impacto de negocio por segmento | Python · pandas | $1,6M de revenue incremental anual |
| 10 | Dashboard ejecutivo | Power BI · DAX | Insights listos para equipos de marketing |

---

## 📊 Resultados Clave

| Métrica | Valor |
|---|---|
| Clientes atendidos | 92.079 |
| Recomendaciones generadas | 460.395 |
| Precision@3 del modelo híbrido | **88,1%** |
| Lift vs baseline aleatorio | **20,8x** |
| Revenue incremental proyectado | **$1.608.793 / año** |
| Sparsity de la matriz | 98,6% (sparse — enfoque híbrido requerido) |

---

## 🤖 Comparación de Modelos

| Modelo | Precision@3 | Precision@5 | Lift@3 |
|---|---|---|---|
| Baseline Aleatorio | 4,2% | 7,0% | 1,0x |
| Filtrado Basado en Contenido | 19,2% | 27,0% | 4,5x |
| Filtrado Colaborativo (SVD) | 89,8% | 91,4% | 21,2x |
| **Híbrido (Final)** | **88,1%** | — | **20,8x** |

> **¿Por qué híbrido?** La matriz usuario-item tiene 98,6% de sparsity — solo 2.161 de 92.079 clientes compraron en más de una categoría. El CF puro no tiene señal para clientes sin historial. El motor híbrido aplica CF donde existe señal, y recurre a CB + reglas de negocio donde no — garantizando que cada cliente recibe una recomendación relevante independientemente de la profundidad de su historial.

---

## 💡 Impacto de Negocio por Segmento

| Segmento | Clientes | Convertidos | Oportunidad de Revenue |
|---|---|---|---|
| Champions | 15.191 | 1.071 | $493.257 |
| At Risk | 14.329 | 1.010 | $468.137 |
| Loyal Customers | 7.310 | 515 | $221.997 |
| Need Attention | 15.025 | 1.059 | $141.396 |
| New Customers | 14.445 | 1.018 | $137.142 |
| Lost | 18.416 | 1.298 | $77.253 |
| Potential Loyalists | 7.363 | 519 | $69.611 |
| **Total** | **92.079** | **6.490** | **$1.608.793** |

*Supuestos: 88% de precisión · 8% tasa de conversión · 1,5 órdenes promedio/año post-conversión*

---

## 🔍 Hallazgos Clave

| Hallazgo | Implicancia de Negocio |
|---|---|
| 97% de los clientes compra una sola vez | El motor de recomendación es la palanca principal para la recompra |
| Sparsity de la matriz: 98,6% | CF puro insuficiente — enfoque híbrido requerido |
| SVD encuentra 6 perfiles de comportamiento latentes | Hogar · Tech · Lifestyle · Moda · Construcción · Premium |
| Champions y At Risk tienen gasto promedio similar ($307 vs $309) | At Risk son Champions que dejaron de comprar — mayor ROI de win-back |
| bed_bath_table ↔ furniture_decor: par de co-compra más frecuente | El cross-sell en categoría hogar es la señal más fuerte del dataset |
| CF agreement en el Híbrido: 98,1% | El híbrido preserva la precisión del CF incorporando robustez del CB |

---

## 📊 Visualizaciones

**Overview del Negocio — Comportamiento de Compra y Segmentación**
![EDA Overview](img/eda_overview.png)

**Análisis de Comportamiento de Compra**
![Purchase Behavior](img/purchase_behavior.png)

**Segmentación RFM de Clientes**
![RFM Segmentation](img/rfm_segmentation.png)

**Análisis de Factores Latentes SVD**
![Latent Factors](img/cf_latent_factors.png)

**Matriz de Similitud entre Categorías**
![Similarity Matrix](img/cb_similarity_matrix.png)

**Impacto de Negocio**
![Business Impact](img/business_impact.png)

---

## 🛠️ Stack Tecnológico

| Capa | Tecnología | Propósito |
|---|---|---|
| Ingeniería de Datos | Python · pandas · numpy | ETL, feature engineering, segmentación RFM |
| Filtrado Colaborativo | scikit-learn · TruncatedSVD | Matrix factorization · modelado de factores latentes |
| Filtrado por Contenido | scikit-learn · cosine similarity | Similitud de categorías · manejo cold-start |
| Reglas de Negocio | Python · pandas | Estrategia de recomendación por segmento |
| Base de Datos | MySQL · SQLAlchemy | Almacenamiento estructurado · modelo de datos production-ready |
| Visualización | matplotlib · seaborn | Gráficos de análisis · evaluación del modelo |
| Dashboard | Power BI · DAX | Reporting ejecutivo · insights para marketing |

---

## 📁 Estructura del Repositorio

```
next-best-offer/
│
├── notebooks/
│   ├── 01_eda_and_feature_engineering.ipynb   # EDA, RFM, feature engineering
│   ├── 02_collaborative_filtering.ipynb        # Modelo SVD · evaluación
│   ├── 03_content_based_filtering.ipynb        # Similitud coseno · perfiles de categoría
│   └── 04_hybrid_engine_and_evaluation.ipynb  # Motor híbrido · impacto de negocio
├── scripts/
│   └── load_to_mysql.py                        # ETL: recomendaciones → MySQL
├── dashboard/
│   └── nbo_dashboard.pbix                      # Dashboard Power BI
├── data/
│   └── processed/                              # Artefactos intermedios (no trackeados)
├── img/                                        # Exportaciones de visualizaciones
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```
---

## 📊 Dataset

Este proyecto utiliza el **Brazilian E-Commerce Public Dataset de Olist**, disponible en [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).

Datos comerciales reales de 2016 a 2018, anonimizados y autorizados para uso público.

---

## 🔗 Proyectos Relacionados

Este proyecto forma parte de una serie de análisis conectados construidos sobre el dataset de Olist:

- [olist-logistics-data-analysis](https://github.com/AndyNavarro77/olist-logistics-data-analysis) — Performance logística e impacto en satisfacción del cliente
- [customer-analytics](https://github.com/AndyNavarro77/customer-analytics) — Segmentación RFM, CLV y análisis de cohortes
- **next-best-offer** ← Estás aquí — Motor de recomendación híbrido

---

## 👤 Autor

**Andrés Navarro** — Analista de Datos · BI · Machine Learning

[![GitHub](https://img.shields.io/badge/GitHub-AndyNavarro77-black?logo=github)](https://github.com/AndyNavarro77)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Conectar-blue?logo=linkedin)](https://www.linkedin.com/in/andrés-navarro77/)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visitar-orange?logo=netlify)](https://andres-navarro-portfolio.netlify.app)

---

*Construido para demostrar ingeniería ML end-to-end en sistemas de recomendación — desde datos transaccionales brutos hasta un motor híbrido production-ready con impacto de negocio cuantificado.*
