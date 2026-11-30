# Data model

- **fact_movies** (17,906 rows): movie_id, title, year, decade, runtime_min, rating, votes
- **dim_genre** (45,291 rows): movie_id, genre
- **dim_decade** (8 rows): decade, decade_label

## Relationships (all many-to-one, single direction)
- dim_genre[movie_id] -> fact_movies[movie_id] (set cross-filter direction to Both, or filter by genre through the bridge)
- fact_movies[decade] -> dim_decade[decade]
