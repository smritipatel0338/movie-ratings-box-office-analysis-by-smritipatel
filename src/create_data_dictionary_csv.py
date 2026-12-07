import csv
from pathlib import Path

Path("docs").mkdir(parents=True, exist_ok=True)

rows = [
    ["Table", "Column", "Type", "Description", "Rule"],
    ["dim_movie", "movie_id", "NUMBER(12) / INTEGER", "Unique identifier for each movie", "Primary Key; non-null; duplicates removed and logged in data_quality_log.csv"],
    ["dim_movie", "title", "VARCHAR2(300) / TEXT", "Official title of the movie", "Not Null; leading and trailing whitespace trimmed"],
    ["dim_movie", "release_date", "DATE", "Theatrical release date", "Standardized YYYY-MM-DD format; invalid or unparseable dates set to NULL and logged"],
    ["dim_movie", "release_year", "NUMBER(4) / INTEGER", "Four-digit release year of the movie", "Valid range 1888 to 2026; out-of-range or missing set to NULL"],
    ["dim_genre", "genre_id", "NUMBER(10) / INTEGER", "Unique surrogate identifier for each genre", "Primary Key; unique per standardized genre"],
    ["dim_genre", "genre_name", "VARCHAR2(100) / TEXT", "Individual genre name", "Not Null; Unique; standardized casing; 'Unspecified' if empty"],
    ["bridge_movie_genre", "movie_id", "NUMBER(12) / INTEGER", "Foreign key referencing dim_movie", "Composite Primary Key (movie_id, genre_id); FK -> dim_movie(movie_id)"],
    ["bridge_movie_genre", "genre_id", "NUMBER(10) / INTEGER", "Foreign key referencing dim_genre", "Composite Primary Key (movie_id, genre_id); FK -> dim_genre(genre_id); maps multi-genre movies"],
    ["fact_box_office", "movie_id", "NUMBER(12) / INTEGER", "Primary and foreign key referencing dim_movie", "Primary Key; FK -> dim_movie(movie_id); 1:1 with dim_movie to prevent double-counting"],
    ["fact_box_office", "budget", "NUMBER(18,2) / REAL", "Movie production budget in USD", "Set to NULL if missing or <= 0; logged under missing/zero budget test case"],
    ["fact_box_office", "revenue", "NUMBER(18,2) / REAL", "Box-office gross revenue in USD", "Set to NULL if missing or <= 0; logged under zero/missing revenue test case"],
    ["fact_box_office", "profit", "NUMBER(18,2) / REAL", "Net box-office profit (revenue - budget)", "Calculated only when is_valid_financial = 1 (both budget > 0 and revenue > 0)"],
    ["fact_box_office", "roi_pct", "NUMBER(12,2) / REAL", "Return on investment percentage ((profit / budget) * 100)", "Calculated only when is_valid_financial = 1"],
    ["fact_box_office", "rating", "NUMBER(4,2) / REAL", "Average audience or critic rating score", "Valid scale 0.00 to 10.00; out-of-range values set to NULL and logged"],
    ["fact_box_office", "vote_count", "NUMBER(12) / INTEGER", "Total count of ratings/votes received", "Non-negative integer (>= 0); defaults to 0 if missing"],
    ["fact_box_office", "is_valid_financial", "NUMBER(1) / INTEGER", "Flag indicating valid positive budget and revenue", "1 = valid (budget > 0 and revenue > 0), 0 = missing/zero budget or revenue"],
]

with open("docs/data_dictionary.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)

print("Saved docs/data_dictionary.csv successfully.")
