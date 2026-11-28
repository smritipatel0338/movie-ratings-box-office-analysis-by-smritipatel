# 03. Software Requirements Specification (SRS) — Movie Ratings and Box-Office Analysis

## 1. Introduction
This document defines the requirements for **Project 22: Movie Ratings and Box-Office Analysis**, built using **Python**, **Oracle SQL**, and **Power BI**.

## 2. Overall Description
* **Users:** Project evaluators, faculty mentors, data analysts, and repository reviewers.
* **Assumptions:** Monetary figures are in a consistent currency (USD), and a single movie can belong to one or multiple genres.
* **Constraints:** Profit and ROI are calculated only on records with valid positive budget and revenue (`is_valid_financial = 1`) so missing budgets or zero revenues do not distort financial averages.

## 3. Functional Requirements

| ID | Requirement | Priority |
| :--- | :--- | :--- |
| **FR1** | Merge and clean movie ratings and box-office fields in Python (`pandas`). | High |
| **FR2** | Handle missing budgets, zero revenues, and multiple genres per movie, recording affected rows in `data_quality_log.csv`. | High |
| **FR3** | Create star-schema tables (`dim_movie`, `dim_genre`, `bridge_movie_genre`, `fact_box_office`), load cleaned data, and build queries/views in Oracle SQL. | High |
| **FR4** | Compute genre-level aggregates, release-year trends, and the Top 10 movies by net profit (`Revenue - Budget`). | High |
| **FR5** | Build a Power BI dashboard (`.pbix`) with KPI cards, genre and release-year visuals, slicers, and drill-downs. | Medium |

## 4. Non-Functional Requirements

| ID | Requirement | How It Is Measured |
| :--- | :--- | :--- |
| **NFR1** | Accuracy & cross-tool consistency | Reconcile genre averages, totals, and Top 10 profitable movies across Python, Oracle SQL, and Power BI, plus manual checks on 3 genres. |
| **NFR2** | Auditability & no silent row drops | Confirm `data_quality_log.csv` logs every cleaning rule with exact `rows_affected` counts. |
| **NFR3** | Usability & clarity | Verify slicers, drill-downs, and charts display clearly without errors during evaluation and demo video playback. |

## 5. Data Requirements
* Raw dataset must provide movie identifiers, titles, release dates/years, genre values, budgets, revenues, and ratings/vote counts.
* Cleaned outputs (`dim_movie.csv`, `dim_genre.csv`, `bridge_movie_genre.csv`, `fact_box_office.csv`, and `data_quality_log.csv`) must be structured and ready for Oracle SQL loading and Power BI ingestion.

## 6. Acceptance Criteria
* Genre-level rating and revenue figures are accurate and match manual verification for 3 genres.
* Multi-genre handling, missing budgets, and zero revenues are properly handled and documented.
* Top 10 movies by profit (`Revenue - Budget`) are shown accurately, and all required project deliverables are complete.