# Census Income: Who Earns Over $50K

**Tool:** Python  |  **Domain:** Demographics

A Python classification project on the UCI Adult dataset: predict whether a person earns over 50K a year. It cleans missing values, compares two models by AUC on held-out data and looks at which factors matter and how income differs by education, hours and sex.

## Data

- **Dataset:** Adult (Census Income) dataset, 1994 US census extract
- **Source:** UCI Machine Learning Repository
- **Size used:** 30,139 rows
- **Period:** 1994 census

**Skills:** pandas, scikit-learn, Classification, ROC AUC, Imbalanced classes

## Cleaning and preparation

1. 24 exact duplicate rows removed.
2. 2,398 rows with a missing workclass, occupation or country (marked ? in the file) dropped. 30,139 of 32,561 rows kept.
3. Dropped the education text column (education_num holds the same information) and the survey weight fnlwgt.
4. Categorical columns one-hot encoded; stratified 75/25 split because only about a quarter earn over 50K.

## Key findings

1. 24.9% of people in the data earn over 50K, so accuracy alone is misleading: always guessing 'under 50K' scores 75%.
2. Logistic regression: AUC 0.901, accuracy 84.5%. Gradient boosting: AUC 0.920, accuracy 86.0%.
3. Top drivers: marital_status_Married-civ-spouse, education_num, capital_gain, age.
4. Share earning over 50K ranges from 5% (9th) to 75% (Prof-school).
5. By weekly hours: 6% at 20 hours or fewer against 42% above 50 hours. By sex in this 1994 sample: men 31%, women 11%. The data reflects 1994 and should not be used to make decisions about individuals.

## Screenshots

![adult-income-drivers.png](images/adult-income-drivers.png)
![adult-income-hours_sex.png](images/adult-income-hours_sex.png)

## Files

Everything in this folder is the project package (scripts, queries, cleaned data or workbook).

Live write-up: https://islam-abed.pages.dev/projects/adult-income.html

Practice project on a public dataset. The dataset belongs to its publisher; the source is credited above.
