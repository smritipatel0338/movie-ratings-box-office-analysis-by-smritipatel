# 02. One-Page Project Synopsis — Movie Ratings and Box-Office Analysis

## Problem
Studios and analysts lack clear visibility into how genres, budgets, and ratings relate to box-office profitability because raw datasets contain missing budgets, zero-revenue records, and multi-genre strings.

## Objectives
* Merge and clean movie ratings and box-office data in Python with full audit logging.
* Model a relational star schema and analytical views in Oracle SQL.
* Build an interactive Power BI dashboard showing genre, release-year, and top-profit insights.
* Manually verify averages for 3 genres and document all edge cases and findings.

## Scope
* **In-Scope:** Movie metadata, release dates/years, ratings and vote counts, budgets, revenues, multi-genre normalization, Python cleaning, Oracle SQL DDL/queries/views, and Power BI `.pbix` reporting.
* **Out-of-Scope:** Live streaming metrics, real-time box-office APIs, and predictive machine learning models.

## Data Source
Public **IMDb** or **TMDB** movie dataset (including ratings, genres, budget, and revenue; dataset link and license documented in the repository).

## Tools
* **Python** (`pandas`, `numpy`) for data merging, cleaning, and quality logging
* **Oracle SQL** for star-schema DDL, data loading, analytical queries, and views
* **Power BI** for interactive KPI cards, genre and release-year visuals, slicers, and drill-downs

## Deliverables
Problem statement and KPI definitions; ER or star-schema diagram; Python cleaning script/notebook; Oracle SQL scripts (DDL, load, queries, views); Power BI dashboard (`.pbix`) with slicers and drill-down; data-quality report; insights summary; `README.md`; GitHub repository; and demo video.

## 6-Week Plan

| Week | Plan |
| :--- | :--- |
| **Week 1** | Finalize problem statement, KPIs, synopsis, SRS, and data dictionary; set up GitHub folders. |
| **Week 2** | Place raw IMDb/TMDB dataset in `data/raw/` and run Python cleaning + `data_quality_log.csv`. |
| **Week 3** | Create star-schema ER diagram, Oracle DDL tables, data load scripts, and SQL queries/views. |
| **Week 4** | Build Power BI dashboard with KPI cards, genre/year visuals, Top 10 profit visual, slicers, and drill-down. |
| **Week 5** | Manually verify 3 genres; test missing budget, multi-genre, and zero-revenue edge cases; write reports. |
| **Week 6** | Finalize `README.md`, record demo video, verify all deliverables, and push final commit to GitHub. |

## Expected Outcome
A verified, end-to-end analytics project delivering accurate genre-level ratings and revenues, transparent multi-genre handling, Top 10 profitable movies, and an interactive dashboard.