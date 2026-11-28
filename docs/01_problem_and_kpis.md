# 01. Problem Statement and KPI Definitions — Movie Ratings and Box-Office Analysis

## Problem Statement
Film studios and distributors commit substantial production and marketing budgets without clear visibility into how audience ratings and genre selection drive box-office profitability. Raw movie datasets frequently suffer from missing budgets, zero-revenue entries, and multi-genre classifications that distort genre-level averages if analyzed naively. This project builds an end-to-end Python, Oracle SQL, and Power BI analytics workflow on IMDb/TMDB movie data to clean financial anomalies, normalize multi-genre relationships, and uncover profitability and rating trends.

## Measurable Objectives
1. **Clean and reconcile movie ratings and box-office records** in Python (`pandas`), explicitly handling and logging missing budgets, zero revenues, and multi-genre entries without silent row drops.
2. **Design and implement a star schema in Oracle SQL** (`dim_movie`, `dim_genre`, `bridge_movie_genre`, `fact_box_office`) and verify average rating and average revenue for **3 genres** against manual calculations.
3. **Rank the Top 10 movies by net profit** (`Revenue - Budget`) and compute genre-level and release-year metrics using Oracle SQL queries and views.
4. **Build an interactive Power BI dashboard (`.pbix`)** with KPI cards, genre and release-year visuals, slicers, and drill-downs reconciled with SQL totals.

## Business Questions
1. Which genres generate the highest average box-office revenue, net profit, and ROI?
2. How do audience/critic ratings compare with net box-office profit across genres and individual films?
3. Which 10 movies achieve the highest net profit, and how do their budgets, revenues, and ratings compare?
4. How have movie release counts, ratings, and box-office revenues trended across release years?
5. How do missing budgets, zero revenues, and multi-genre assignments affect genre-level averages?

## KPI Definitions
* **Total Revenue:** Sum of valid box-office revenue (`revenue > 0`).
* **Total Budget:** Sum of valid production budget (`budget > 0`).
* **Net Profit:** `Revenue - Budget` (computed for financially valid records where both `budget > 0` and `revenue > 0`).
* **ROI %:** `((Revenue - Budget) / Budget) * 100` (computed where `budget > 0` and `revenue > 0`).
* **Average Rating:** Mean rating score (`0–10` scale) across rated movies.
* **Top 10 Movies by Profit:** Top 10 films ranked in descending order of `Net Profit` (`Revenue - Budget`).