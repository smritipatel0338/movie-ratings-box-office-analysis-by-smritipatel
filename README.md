# movie-ratings-box-office-analysis-by-smritipatel
## Dataset Source & License
* **Dataset:** TMDB 5000 Movie Dataset (`tmdb_5000_movies.csv`)
* **Source URL:** https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata
* **License:** Other (specified in description)

> **Attribution:** This dataset was generated from The Movie Database API. This product uses the TMDb API but is not endorsed or certified by TMDb.
# Movie Ratings & Box-Office Analysis

An end-to-end data analytics pipeline exploring box-office profitability, audience ratings, genre dynamics, and longitudinal release trends across **4,803 films** from the TMDb 5000 dataset. Built using **Python** for data cleaning, schema generation, and diagramming, **Oracle SQL** for relational warehousing and analytical views, and **Power BI** for interactive executive reporting.

---

## Project Architecture & Workflow

1. **Extract & Transform (`src/`):** Cleaned and merged raw data (`clean_and_merge.py`), generated data dictionary artifacts (`create_data_dictionary.py`), generated SQL load scripts (`make_load_sql.py`), and rendered schema diagrams (`make_schema_diagram.py`), exporting normalized star-schema CSVs (`dim_movie.csv`, `dim_genre.csv`, `bridge_movie_genre.csv`, `fact_box_office.csv`).
2. **Data Warehousing (`sql/`):** Defined tables and constraints (`01_ddl.sql`), loaded datasets (`02_load.sql`), verified **4,803** unique movies and genre counts, and created analytical views (`03_queries_and_views.sql`).
3. **Interactive Reporting (`dashboard/` & `assets/`):** Modeled the star schema in Power BI with bidirectional bridge filtering, authored DAX measures to prevent multi-genre double-counting, and built an executive report.

![Star Schema Diagram](assets/star_schema_diagram.png)
![POWER BI DASHBOARD ](powerbi_dashboard.png)
![POWER BI data model ](powerbi_datamodel.png)
![sql row count ](sql_row_counts.png)
![sql view preview ](sql_views_preview.png)
![sql view preview part 2](sql_views_previews1.png)

---

## Key Analytical Highlights

* **Dataset Scale & Genre Coverage:** Evaluated **4,803 unique films** across multi-genre classifications without double-counting titles (`Drama`: 2,297 movies; `Horror`: 519 movies; `Animation`: 234 movies).
* **Financial Data Hygiene:** Separated valid financial records (`is_valid_financial = 1`, where both `budget > 0` and `revenue > 0`) from missing or zero-reported financial entries so profitability averages and rankings remain accurate.
* **Genre & Trend Insights:** Compares genre-level profit, revenue, and ratings alongside longitudinal box-office trends across release years and top-grossing profitable movies.

---

## Repository Structure

```text
movie-ratings-box-office-analysis-by-smritipatel/
├── .github/
├── assets/
│   ├── powerbi_dashboard.png
│   ├── powerbi_datamodel.png
│   ├── sql_row_counts.png
│   ├── sql_views_preview.png
│   └── star_schema_diagram.png
├── dashboard/
│   └── movie_box_office_dashboard.pbix
├── data/
│   ├── clean/
│   └── raw/
├── docs/
│   ├── 01_problem_and_kpi_spec.md
│   ├── 02_synopsis.md
│   ├── 03_srs.md
│   ├── data_dictionary.csv
│   └── star_schema_diagram.png
├── sql/
│   ├── 01_ddl.sql
│   ├── 02_load.sql
│   └── 03_queries_and_views.sql
├── src/
│   ├── clean_and_merge.py
│   ├── create_data_dictionary.py
│   ├── make_load_sql.py
│   └── make_schema_diagram.py
├── .gitignore
└── README.md