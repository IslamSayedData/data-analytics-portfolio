# Wine Quality: What Makes a Wine Rated 7 or Higher

**Tool:** Python  |  **Domain:** Food and beverage

A Python project on the physicochemical tests and tasting scores of Portuguese Vinho Verde wines. It cleans duplicates and extreme values, explores which measurements move with quality and predicts whether a wine scores 7 or higher.

## Data

- **Dataset:** Wine Quality (red and white Vinho Verde)
- **Source:** UCI Machine Learning Repository (Cortez et al., 2009)
- **Size used:** 5,302 rows
- **Period:** 2004-2007 samples

**Skills:** pandas, scikit-learn, Correlation, Class imbalance, ROC AUC

## Cleaning and preparation

1. 1,177 exact duplicate rows removed (the files contain many repeated tests).
2. Red and white files combined with a type column.
3. Dropped rows above the 99.9th percentile for residual sugar and sulfur dioxide (clear outliers).
4. Target: quality 7 or higher counts as good (19.0% of wines), so classes are imbalanced and class weights were used.
5. 5,302 of 6,497 rows kept; stratified 75/25 split.

## Key findings

1. Alcohol has the strongest link to quality (correlation 0.47); the most negative is density (-0.34).
2. Random forest AUC 0.863 (accuracy 83.7%); logistic regression AUC 0.840.
3. Top features: alcohol, density, volatile acidity, chlorides.
4. Average quality: red 5.62, white 5.86.
5. Quality scores are taster opinions and are concentrated at 5 and 6, so predictions for extreme scores are limited.

## Screenshots

![wine-quality-quality.png](images/wine-quality-quality.png)
![wine-quality-importance.png](images/wine-quality-importance.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/wine-quality.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
