import ast
from pathlib import Path
import numpy as np
import pandas as pd

RAW_DIR = Path("data/raw")
CLEAN_DIR = Path("data/clean")
CLEAN_DIR.mkdir(parents=True, exist_ok=True)

quality_log = []


def log_issue(issue: str, rule_applied: str, rows_affected: int) -> None:
    quality_log.append({
        "issue": issue,
        "rule_applied": rule_applied,
        "rows_affected": int(max(rows_affected, 0)),
    })


def pick_column(df: pd.DataFrame, candidates: list[str]) -> str | None:
    lower_map = {c.lower().strip(): c for c in df.columns}
    for cand in candidates:
        if cand.lower() in lower_map:
            return lower_map[cand.lower()]
    return None


def parse_genres(raw_val) -> list[str]:
    if pd.isna(raw_val):
        return ["Unspecified"]
    text = str(raw_val).strip()
    if not text or text in ("[]", "nan", "None"):
        return ["Unspecified"]

    if text.startswith("["):
        try:
            parsed = ast.literal_eval(text)
            if isinstance(parsed, list):
                names = []
                for item in parsed:
                    if isinstance(item, dict) and item.get("name"):
                        names.append(str(item["name"]).strip().title())
                    elif isinstance(item, str) and item.strip():
                        names.append(item.strip().title())
                if names:
                    return list(dict.fromkeys(names))
        except (ValueError, SyntaxError):
            pass

    normalized = text.replace("|", ",").replace("/", ",")
    parts = [p.strip().title() for p in normalized.split(",") if p.strip()]
    return list(dict.fromkeys(parts)) if parts else ["Unspecified"]


movies_path = RAW_DIR / "tmdb_5000_movies.csv"
if not movies_path.exists():
    csv_files = [f for f in sorted(RAW_DIR.glob("*.csv")) if "credit" not in f.stem.lower()]
    if not csv_files:
        raise FileNotFoundError("No movie CSV file found in data/raw/.")
    movies_path = csv_files[0]

movies_df = pd.read_csv(movies_path, low_memory=False)

id_col = pick_column(movies_df, ["id", "movie_id", "tconst", "imdb_id"])
title_col = pick_column(movies_df, ["title", "original_title", "primary_title", "name"])
date_col = pick_column(movies_df, ["release_date", "date"])
year_col = pick_column(movies_df, ["release_year", "year", "start_year"])
budget_col = pick_column(movies_df, ["budget", "production_budget"])
revenue_col = pick_column(movies_df, ["revenue", "box_office", "worldwide_gross", "gross"])
genre_col = pick_column(movies_df, ["genres", "genre"])
rating_col = pick_column(movies_df, ["vote_average", "rating", "imdb_rating", "average_rating"])
votes_col = pick_column(movies_df, ["vote_count", "votes", "num_votes"])

if id_col is None:
    raise ValueError(f"Could not find movie ID column in {list(movies_df.columns)}")

movies_df["movie_id"] = pd.to_numeric(movies_df[id_col], errors="coerce")
bad_id_mask = movies_df["movie_id"].isna()
log_issue("Missing or non-numeric movie_id", "Removed rows without a valid numeric movie_id.", bad_id_mask.sum())
movies_df = movies_df[~bad_id_mask].copy()
movies_df["movie_id"] = movies_df["movie_id"].astype(np.int64)

credits_path = RAW_DIR / "tmdb_5000_credits.csv"
if credits_path.exists():
    credits_df = pd.read_csv(credits_path, low_memory=False)
    c_id_col = pick_column(credits_df, ["movie_id", "id"])
    if c_id_col:
        credits_df["movie_id"] = pd.to_numeric(credits_df[c_id_col], errors="coerce")
        valid_c_ids = set(credits_df["movie_id"].dropna().astype(np.int64))
        matched_cnt = movies_df["movie_id"].isin(valid_c_ids).sum()
        log_issue(
            "Verified movie_id alignment with credits table",
            f"Checked movie_id overlap between {movies_path.name} and {credits_path.name} ({matched_cnt} matched).",
            matched_cnt,
        )

dup_mask = movies_df.duplicated(subset=["movie_id"], keep="first")
log_issue("Duplicate movie_id records", "Kept first occurrence per movie_id and removed duplicate rows.", dup_mask.sum())
movies_df = movies_df[~dup_mask].copy()

movies_df["title"] = movies_df[title_col].astype(str).str.strip() if title_col else "Untitled"
movies_df.loc[movies_df["title"].isin(["", "nan", "None"]), "title"] = "Untitled"

if date_col:
    parsed_dt = pd.to_datetime(movies_df[date_col], errors="coerce")
    bad_dt_mask = movies_df[date_col].notna() & parsed_dt.isna()
    log_issue("Invalid or unparseable release_date", "Set invalid dates to NaT while keeping the movie record.", bad_dt_mask.sum())
    movies_df["release_date"] = parsed_dt
    movies_df["release_year"] = movies_df["release_date"].dt.year
elif year_col:
    movies_df["release_date"] = pd.NaT
    movies_df["release_year"] = pd.to_numeric(movies_df[year_col], errors="coerce")
else:
    movies_df["release_date"] = pd.NaT
    movies_df["release_year"] = np.nan

bad_year_mask = movies_df["release_year"].notna() & ((movies_df["release_year"] < 1888) | (movies_df["release_year"] > 2026))
log_issue("Out-of-range release_year", "Set release_year outside 1888-2026 to NaN without dropping row.", bad_year_mask.sum())
movies_df.loc[bad_year_mask, "release_year"] = np.nan

raw_budget = pd.to_numeric(movies_df[budget_col], errors="coerce") if budget_col else pd.Series(np.nan, index=movies_df.index)
raw_revenue = pd.to_numeric(movies_df[revenue_col], errors="coerce") if revenue_col else pd.Series(np.nan, index=movies_df.index)

missing_budget_mask = raw_budget.isna() | (raw_budget <= 0)
zero_revenue_mask = raw_revenue.isna() | (raw_revenue <= 0)

log_issue("Missing or zero budget", "Set missing/non-positive budget to NaN and tracked via is_valid_financial.", missing_budget_mask.sum())
log_issue("Zero or missing revenue", "Set zero/missing/non-positive revenue to NaN and tracked via is_valid_financial.", zero_revenue_mask.sum())

movies_df["is_valid_financial"] = np.where((~missing_budget_mask) & (~zero_revenue_mask), 1, 0).astype(np.int64)
movies_df["budget"] = np.where(~missing_budget_mask, raw_budget, np.nan)
movies_df["revenue"] = np.where(~zero_revenue_mask, raw_revenue, np.nan)
movies_df["profit"] = np.where(movies_df["is_valid_financial"] == 1, movies_df["revenue"] - movies_df["budget"], np.nan)
movies_df["roi_pct"] = np.where(
    movies_df["is_valid_financial"] == 1,
    ((movies_df["profit"] / movies_df["budget"]) * 100.0).round(2),
    np.nan,
)

movies_df["rating"] = pd.to_numeric(movies_df[rating_col], errors="coerce") if rating_col else np.nan
bad_rating_mask = movies_df["rating"].notna() & ((movies_df["rating"] < 0) | (movies_df["rating"] > 10))
log_issue("Out-of-range rating score", "Set rating values outside 0-10 to NaN without dropping row.", bad_rating_mask.sum())
movies_df.loc[bad_rating_mask, "rating"] = np.nan
movies_df["rating"] = movies_df["rating"].round(2)

movies_df["vote_count"] = pd.to_numeric(movies_df[votes_col], errors="coerce").fillna(0).astype(np.int64) if votes_col else 0

genre_series = movies_df[genre_col] if genre_col else pd.Series(["Unspecified"] * len(movies_df), index=movies_df.index)
parsed_genres = genre_series.apply(parse_genres)

multi_genre_mask = parsed_genres.apply(len) > 1
log_issue("Multiple genres per movie", "Split multi-genre values into bridge_movie_genre rows mapped to dim_genre.", multi_genre_mask.sum())

dim_movie = movies_df[["movie_id", "title", "release_date", "release_year"]].copy()
dim_movie["release_date"] = dim_movie["release_date"].dt.strftime("%Y-%m-%d")
dim_movie["release_year"] = dim_movie["release_year"].astype("Int64")

fact_box_office = movies_df[[
    "movie_id", "budget", "revenue", "profit", "roi_pct", "rating", "vote_count", "is_valid_financial"
]].copy()

bridge_records = []
for mid, g_list in zip(movies_df["movie_id"], parsed_genres):
    for g_name in g_list:
        bridge_records.append({"movie_id": int(mid), "genre_name": g_name})

bridge_temp = pd.DataFrame(bridge_records).drop_duplicates()
unique_genre_names = sorted(bridge_temp["genre_name"].unique())

dim_genre = pd.DataFrame({
    "genre_id": range(1, len(unique_genre_names) + 1),
    "genre_name": unique_genre_names,
})

bridge_movie_genre = (
    bridge_temp.merge(dim_genre, on="genre_name", how="left")[["movie_id", "genre_id"]]
    .dropna()
    .drop_duplicates()
)
bridge_movie_genre["movie_id"] = bridge_movie_genre["movie_id"].astype(np.int64)
bridge_movie_genre["genre_id"] = bridge_movie_genre["genre_id"].astype(np.int64)

dim_movie.to_csv(CLEAN_DIR / "dim_movie.csv", index=False)
dim_genre.to_csv(CLEAN_DIR / "dim_genre.csv", index=False)
bridge_movie_genre.to_csv(CLEAN_DIR / "bridge_movie_genre.csv", index=False)
fact_box_office.to_csv(CLEAN_DIR / "fact_box_office.csv", index=False)
pd.DataFrame(quality_log, columns=["issue", "rule_applied", "rows_affected"]).to_csv(
    CLEAN_DIR / "data_quality_log.csv", index=False
)

print("Cleaning complete! Files in data/clean/:")
for f in sorted(CLEAN_DIR.glob("*.csv")):
    print(" -", f.name)