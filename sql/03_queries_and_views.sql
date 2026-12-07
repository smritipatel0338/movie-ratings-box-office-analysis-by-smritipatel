-- 1. Genre-level aggregates
CREATE OR REPLACE VIEW v_genre_performance AS
SELECT
    g.genre_id,
    g.genre_name,
    COUNT(DISTINCT f.movie_id)                                          AS movie_count,
    ROUND(AVG(f.rating), 2)                                             AS avg_rating,
    ROUND(AVG(CASE WHEN f.budget > 0 THEN f.budget END), 2)             AS avg_budget,
    ROUND(AVG(CASE WHEN f.revenue > 0 THEN f.revenue END), 2)           AS avg_revenue,
    ROUND(AVG(CASE WHEN f.is_valid_financial = 1 THEN f.profit END), 2) AS avg_profit
FROM dim_genre g
JOIN bridge_movie_genre b ON g.genre_id = b.genre_id
JOIN fact_box_office f    ON b.movie_id = f.movie_id
GROUP BY g.genre_id, g.genre_name;

SELECT * FROM v_genre_performance ORDER BY avg_profit DESC NULLS LAST;

-- 2. Release-year trends
CREATE OR REPLACE VIEW v_yearly_trends AS
SELECT
    m.release_year,
    COUNT(*)                                                         AS movie_count,
    ROUND(AVG(f.rating), 2)                                          AS avg_rating,
    SUM(CASE WHEN f.revenue > 0 THEN f.revenue ELSE 0 END)           AS total_revenue,
    SUM(CASE WHEN f.is_valid_financial = 1 THEN f.profit ELSE 0 END) AS total_profit
FROM dim_movie m
JOIN fact_box_office f ON m.movie_id = f.movie_id
WHERE m.release_year IS NOT NULL
GROUP BY m.release_year;

SELECT * FROM v_yearly_trends ORDER BY release_year DESC;

-- 3. Top 10 movies by profit using DENSE_RANK()
CREATE OR REPLACE VIEW v_top10_movies_by_profit AS
SELECT
    profit_rank,
    movie_id,
    title,
    release_year,
    budget,
    revenue,
    net_profit,
    rating
FROM (
    SELECT
        m.movie_id,
        m.title,
        m.release_year,
        f.budget,
        f.revenue,
        (f.revenue - f.budget) AS net_profit,
        f.rating,
        DENSE_RANK() OVER (ORDER BY (f.revenue - f.budget) DESC) AS profit_rank
    FROM dim_movie m
    JOIN fact_box_office f ON m.movie_id = f.movie_id
    WHERE f.is_valid_financial = 1
      AND f.revenue IS NOT NULL
      AND f.budget IS NOT NULL
)
WHERE profit_rank <= 10
ORDER BY profit_rank, title;

SELECT * FROM v_top10_movies_by_profit;