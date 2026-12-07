from pathlib import Path
import pandas as pd

Path("sql").mkdir(parents=True, exist_ok=True)
clean = Path("data/clean")

def sql_str(val):
    if pd.isna(val) or str(val).strip() == "":
        return "NULL"
    escaped = str(val).replace("'", "''")
    if "&" in escaped:
        parts = [f"'{p}'" for p in escaped.split("&")]
        return " || CHR(38) || ".join(parts)
    return f"'{escaped}'"

def sql_num(val):
    if pd.isna(val) or str(val).strip() == "":
        return "NULL"
    return str(val)

lines = ["-- Auto-generated INSERT statements for Oracle Live SQL\n"]

# 1. dim_movie
dm = pd.read_csv(clean / "dim_movie.csv")
for _, r in dm.iterrows():
    dt = f"DATE '{r['release_date']}'" if pd.notna(r['release_date']) and str(r['release_date']).strip() else "NULL"
    lines.append(f"INSERT INTO dim_movie (movie_id, title, release_date, release_year) VALUES ({int(r['movie_id'])}, {sql_str(r['title'])}, {dt}, {sql_num(r['release_year'])});")

# 2. dim_genre
dg = pd.read_csv(clean / "dim_genre.csv")
for _, r in dg.iterrows():
    lines.append(f"INSERT INTO dim_genre (genre_id, genre_name) VALUES ({int(r['genre_id'])}, {sql_str(r['genre_name'])});")

# 3. bridge_movie_genre
bg = pd.read_csv(clean / "bridge_movie_genre.csv")
for _, r in bg.iterrows():
    lines.append(f"INSERT INTO bridge_movie_genre (movie_id, genre_id) VALUES ({int(r['movie_id'])}, {int(r['genre_id'])});")

# 4. fact_box_office
fb = pd.read_csv(clean / "fact_box_office.csv")
for _, r in fb.iterrows():
    lines.append(f"INSERT INTO fact_box_office (movie_id, budget, revenue, profit, roi_pct, rating, vote_count, is_valid_financial) VALUES ({int(r['movie_id'])}, {sql_num(r['budget'])}, {sql_num(r['revenue'])}, {sql_num(r['profit'])}, {sql_num(r['roi_pct'])}, {sql_num(r['rating'])}, {int(r['vote_count'])}, {int(r['is_valid_financial'])});")

lines.append("\nCOMMIT;\n")
Path("sql/02_load.sql").write_text("\n".join(lines), encoding="utf-8")
print("Generated sql/02_load.sql successfully.")
