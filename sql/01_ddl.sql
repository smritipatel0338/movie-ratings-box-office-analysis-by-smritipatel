-- sql/01_ddl.sql
-- Star schema DDL for Movie Ratings and Box-Office Analysis (Oracle SQL)

DROP TABLE bridge_movie_genre CASCADE CONSTRAINTS;
DROP TABLE fact_box_office CASCADE CONSTRAINTS;
DROP TABLE dim_genre CASCADE CONSTRAINTS;
DROP TABLE dim_movie CASCADE CONSTRAINTS;

CREATE TABLE dim_movie (
    movie_id     NUMBER(12)     CONSTRAINT pk_dim_movie PRIMARY KEY,
    title        VARCHAR2(300)  CONSTRAINT nn_dim_movie_title NOT NULL,
    release_date DATE,
    release_year NUMBER(4)      CONSTRAINT ck_dim_movie_year CHECK (release_year IS NULL OR (release_year BETWEEN 1888 AND 2026))
);

CREATE TABLE dim_genre (
    genre_id   NUMBER(10)    CONSTRAINT pk_dim_genre PRIMARY KEY,
    genre_name VARCHAR2(100) CONSTRAINT nn_dim_genre_name NOT NULL CONSTRAINT uq_dim_genre_name UNIQUE
);

CREATE TABLE bridge_movie_genre (
    movie_id NUMBER(12) CONSTRAINT nn_bridge_movie_id NOT NULL,
    genre_id NUMBER(10) CONSTRAINT nn_bridge_genre_id NOT NULL,
    CONSTRAINT pk_bridge_movie_genre PRIMARY KEY (movie_id, genre_id),
    CONSTRAINT fk_bridge_movie FOREIGN KEY (movie_id) REFERENCES dim_movie (movie_id),
    CONSTRAINT fk_bridge_genre FOREIGN KEY (genre_id) REFERENCES dim_genre (genre_id)
);

CREATE TABLE fact_box_office (
    movie_id           NUMBER(12)    CONSTRAINT pk_fact_box_office PRIMARY KEY,
    budget             NUMBER(18,2),
    revenue            NUMBER(18,2),
    profit             NUMBER(18,2),
    roi_pct            NUMBER(12,2),
    rating             NUMBER(4,2)   CONSTRAINT ck_fact_rating CHECK (rating IS NULL OR (rating BETWEEN 0 AND 10)),
    vote_count         NUMBER(12)    DEFAULT 0 CONSTRAINT nn_fact_votes NOT NULL,
    is_valid_financial NUMBER(1)     DEFAULT 0 CONSTRAINT ck_fact_valid_fin CHECK (is_valid_financial IN (0, 1)),
    CONSTRAINT fk_fact_movie FOREIGN KEY (movie_id) REFERENCES dim_movie (movie_id)
);