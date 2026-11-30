# Report layout spec

## Page 1: Overview
- KPI cards: Movies, Avg Rating, Total Votes, Avg Runtime
- Column chart: Avg Rating by dim_decade[decade_label]
- Bar chart: Avg Rating by dim_genre[genre] (genres with at least 200 movies)
- Line chart: Movies by fact_movies[year]
- Slicers: dim_decade[decade_label], dim_genre[genre]

## Page 2: Explore movies
- Scatter: runtime_min (x) vs rating (y), size = votes
- Table: title, year, rating, votes (Top N filter 25 by votes)
- Card: Top Rated Title
- Slicer: fact_movies[year] range
