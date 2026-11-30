"""Telecom churn analysis (pandas). Run: python churn_analysis.py  (needs churn_data.csv in the same folder)"""
import pandas as pd
df = pd.read_csv("churn_data.csv")
print("Overall churn %:", round(df.churned.mean() * 100, 1))
for col in ["contract", "internet_service"]:
    print(f"\nChurn % by {col}"); print((df.groupby(col).churned.mean() * 100).round(1))
bands = pd.cut(df.tenure_months, [0, 6, 12, 24, 72], labels=["0-6", "7-12", "13-24", "25+"])
print("\nChurn % by tenure band"); print((df.groupby(bands, observed=True).churned.mean() * 100).round(1))
print("\nChurn % by support calls (4 = 4 or more)"); print((df.groupby(df.support_calls_6m.clip(upper=4)).churned.mean() * 100).round(1))
risk = df[(df.contract == "Month-to-month") & (df.tenure_months <= 12)]
print("\nHigh-risk segment: month-to-month, tenure <= 12 months")
print("customers:", len(risk), "churn %:", round(risk.churned.mean() * 100, 1))
print("annual revenue lost to churn (EGP):", df[df.churned == 1].monthly_charges_egp.sum() * 12)
