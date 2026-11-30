# California Housing Prices: Predicting Median House Value

**Tool:** Python  |  **Domain:** Real estate

A Python analysis of California block-group house values from the 1990 census. It cleans capped and missing values, engineers ratio features, compares a linear model with a random forest on a held-out test set and maps the result.

## Data

- **Dataset:** California Housing (1990 US Census block groups)
- **Source:** Aurelien Geron, Hands-On ML dataset (from the StatLib repository)
- **Size used:** 19,598 rows
- **Period:** 1990 census

**Skills:** pandas, scikit-learn, Feature engineering, Model evaluation, matplotlib

## Cleaning and preparation

1. 207 missing total_bedrooms values filled with the median.
2. 965 block groups with the house value capped at 500,001 removed, because the true value is unknown and would bias a model.
3. Added rooms per household, bedroom ratio and people per household.
4. Removed blocks with more than 20 rooms or 20 people per household (mostly vacation or group housing). 19,598 of 20,640 rows kept.
5. 80/20 train/test split with a fixed random seed (42).

## Key findings

1. Linear regression: test RMSE $61,063, R² 0.62.
2. Random forest: RMSE $45,755, R² 0.79, a clear improvement because prices depend on location in a non-linear way.
3. Most important features: median_income, ocean_proximity_INLAND, pop_per_hh.
4. Median value is highest island ($414,700) and lowest inland ($107,900).
5. The data is from 1990, so values are historical and not a guide to today's market.

## Screenshots

![california-housing-models.png](images/california-housing-models.png)
![california-housing-map.png](images/california-housing-map.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/california-housing.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
