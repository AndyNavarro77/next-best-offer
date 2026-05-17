# 🎯 Next Best Offer — Hybrid Recommendation Engine

> **End-to-end recommendation system built on 92,000+ Olist customers — combining Collaborative Filtering, Content-Based Filtering, and Business Rules to deliver personalized product recommendations with 88% precision and $1.6M in projected annual revenue uplift.**

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange?logo=scikitlearn)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?logo=mysql)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

---

## 🧠 The Business Problem

97% of Olist customers never return after their first purchase.

The platform had no mechanism to connect what customers bought with what they should be offered next. Marketing campaigns were untargeted, every customer received the same message, and the repeat purchase rate sat at 3% — well below industry benchmarks.

> *Without a recommendation engine, Olist was leaving revenue on the table with every single order.*

**The core question:** Given a customer's purchase history, segment, and behavioral profile — what is the single best category to offer them next?

---

## ✅ The Solution

A hybrid recommendation engine that combines three complementary signals:

- **Collaborative Filtering (SVD)** — learns from behavioral patterns across 92K customers to find users with similar tastes
- **Content-Based Filtering** — recommends categories with similar characteristics to what the customer already bought
- **Business Rules Layer** — applies segment-specific logic (Champions get premium cross-sell, New Customers get high-rated affordable categories, At Risk get win-back offers in their core categories)

> *From 108K raw transactions to 460,395 personalized recommendations — one per customer per channel.*

---

## 📐 Architecture Overview

```
┌─────────────────────┐    ┌──────────────────────┐    ┌─────────────────────┐
│   Olist Dataset     │───▶│  Python Pipeline     │───▶│     MySQL DB        │
│  108K transactions  │    │  EDA · RFM · Models  │    │  recommendations    │
│  92K customers      │    │  SVD · CB · Hybrid   │    │  segments · metrics │
│  71 categories      │    └──────────────────────┘    └──────────┬──────────┘
└─────────────────────┘                                            │
                                                    ┌──────────────▼──────────────┐
                                                    │      Power BI Dashboard      │
                                                    │  Segment Overview            │
                                                    │  Revenue Opportunity         │
                                                    │  Model Performance           │
                                                    └─────────────────────────────┘
```

---

## 🔄 Pipeline — Step by Step

| Step | Action | Technology | Business Value |
|---|---|---|---|
| 1 | Load and join 6 Olist tables into master view | Python · pandas | Unified customer + product + review data |
| 2 | EDA: purchase behavior, repeat rates, co-purchase patterns | Python · seaborn | Identify the 97% one-time buyer problem |
| 3 | RFM segmentation — 7 customer segments | Python · pandas | Strategic targeting layer for recommendations |
| 4 | SVD Collaborative Filtering (20 latent factors) | scikit-learn | 89.8% Precision@3 · 21x lift vs random |
| 5 | Content-Based Filtering (cosine similarity) | scikit-learn | Category similarity for cold-start customers |
| 6 | Business Rules scoring by RFM segment | Python · pandas | Strategy layer on top of ML |
| 7 | Weighted Hybrid ensemble (CF-first approach) | Python · numpy | 88.1% Precision@3 · robust across all segments |
| 8 | Evaluation: Precision@K, Lift, CF agreement rate | Python · pandas | Honest model validation |
| 9 | Business impact projection by segment | Python · pandas | $1.6M incremental annual revenue |
| 10 | Executive dashboard | Power BI · DAX | Decision-ready insights for marketing teams |

---

## 📊 Key Results

| Metric | Value |
|---|---|
| Customers served | 92,079 |
| Total recommendations generated | 460,395 |
| Hybrid Precision@3 | **88.1%** |
| Lift vs random baseline | **20.8x** |
| Projected incremental revenue | **$1,608,793 / year** |
| Matrix sparsity | 98.6% (sparse — hybrid approach required) |

---

## 🤖 Model Comparison

| Model | Precision@3 | Precision@5 | Lift@3 |
|---|---|---|---|
| Random Baseline | 4.2% | 7.0% | 1.0x |
| Content-Based Filtering | 19.2% | 27.0% | 4.5x |
| Collaborative Filter (SVD) | 89.8% | 91.4% | 21.2x |
| **Hybrid (Final)** | **88.1%** | — | **20.8x** |

> **Why hybrid?** The user-item matrix has 98.6% sparsity — only 2,161 of 92,079 customers purchased in more than one category. Pure CF has no signal for cold-start customers. The hybrid engine applies CF where signal exists, and falls back to CB + business rules where it doesn't — ensuring every customer receives a relevant recommendation regardless of purchase history depth.

---

## 💡 Business Impact by Segment

| Segment | Customers | Converted | Revenue Opportunity |
|---|---|---|---|
| Champions | 15,191 | 1,071 | $493,257 |
| At Risk | 14,329 | 1,010 | $468,137 |
| Loyal Customers | 7,310 | 515 | $221,997 |
| Need Attention | 15,025 | 1,059 | $141,396 |
| New Customers | 14,445 | 1,018 | $137,142 |
| Lost | 18,416 | 1,298 | $77,253 |
| Potential Loyalists | 7,363 | 519 | $69,611 |
| **Total** | **92,079** | **6,490** | **$1,608,793** |

*Assumptions: 88% precision · 8% conversion rate · 1.5 avg orders/year post-conversion*

---

## 🔍 Key Findings

| Finding | Business Implication |
|---|---|
| 97% of customers buy only once | Recommendation engine is the primary lever for repeat purchase |
| Matrix sparsity: 98.6% | Pure CF insufficient — hybrid approach required |
| SVD finds 6 latent behavioral profiles | Hogar · Tech · Lifestyle · Fashion · Construction · Premium |
| Champions and At Risk have similar avg spend ($307 vs $309) | At Risk are Champions who stopped — highest win-back ROI |
| bed_bath_table ↔ furniture_decor: top co-purchase pair | Home category cross-sell is the strongest signal in the data |
| CF agreement in Hybrid: 98.1% | Hybrid preserves CF precision while adding CB robustness |

---

## 📊 Visualizations

**Business Overview — Purchase Behavior & Segmentation**
![EDA Overview](img/eda_overview.png)

**Purchase Behavior Analysis**
![Purchase Behavior](img/purchase_behavior.png)

**RFM Customer Segmentation**
![RFM Segmentation](img/rfm_segmentation.png)

**SVD Latent Factor Analysis**
![Latent Factors](img/cf_latent_factors.png)

**Category Similarity Matrix**
![Similarity Matrix](img/cb_similarity_matrix.png)

**Business Impact**
![Business Impact](img/business_impact.png)

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| Data Engineering | Python · pandas · numpy | ETL, feature engineering, RFM segmentation |
| Collaborative Filtering | scikit-learn · TruncatedSVD | Matrix factorization · latent factor modeling |
| Content-Based Filtering | scikit-learn · cosine similarity | Category similarity · cold-start handling |
| Business Rules | Python · pandas | Segment-specific recommendation strategy |
| Database | MySQL · SQLAlchemy | Structured storage · production-ready data model |
| Visualization | matplotlib · seaborn | Analysis charts · model evaluation |
| Dashboard | Power BI · DAX | Executive reporting · marketing insights |

---

## 📁 Repository Structure

```
next-best-offer/
│
├── notebooks/
│   ├── 01_eda_and_feature_engineering.ipynb   # EDA, RFM, feature engineering
│   ├── 02_collaborative_filtering.ipynb        # SVD model · evaluation
│   ├── 03_content_based_filtering.ipynb        # Cosine similarity · category profiles
│   └── 04_hybrid_engine_and_evaluation.ipynb  # Hybrid engine · business impact
├── scripts/
│   └── load_to_mysql.py                        # ETL: recommendations → MySQL
├── dashboard/
│   └── nbo_dashboard.pbix                      # Power BI dashboard
├── data/
│   └── processed/                              # Intermediate artifacts (not tracked)
├── img/                                        # Visualization exports
├── .env.example
├── .gitignore
├── requirements.txt
└── README_ES.md
```
---

## 📊 Dataset

This project uses the **Brazilian E-Commerce Public Dataset by Olist**, available on [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).

Real commercial data from 2016–2018, anonymized and authorized for public use.

---

## 🔗 Related Projects

This project is part of a connected analytics series built on the Olist dataset:

- [olist-logistics-data-analysis](https://github.com/AndyNavarro77/olist-logistics-data-analysis) — Logistics performance & customer satisfaction
- [customer-analytics](https://github.com/AndyNavarro77/customer-analytics) — RFM segmentation, CLV & cohort analysis
- **next-best-offer** ← You are here — Hybrid recommendation engine

---

## 👤 Author

**Andrés Navarro** — Data Analyst · BI · Machine Learning

[![GitHub](https://img.shields.io/badge/GitHub-AndyNavarro77-black?logo=github)](https://github.com/AndyNavarro77)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?logo=linkedin)](https://www.linkedin.com/in/andrés-navarro77/)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-orange?logo=netlify)](https://andres-navarro-portfolio.netlify.app)

---

*Built to demonstrate end-to-end ML engineering for recommendation systems — from raw transactional data to a production-ready hybrid engine with quantified business impact.*
