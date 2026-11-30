# Bank Marketing: drivers of term-deposit subscription (real data)

Source: Moro, S., Rita, P., & Cortez, P. (2014). Bank Marketing [Dataset]. UCI Machine Learning Repository. https://archive.ics.uci.edu/dataset/222/bank+marketing
Licence: CC BY 4.0 as listed by UCI. p2_bank_clean.csv.gz is a cleaned derivative of bank-additional-full.csv (duplicates removed, pdays flag added), shared with the same attribution.

To reproduce: put bank-additional/bank-additional-full.csv next to the script, create out/ and out/charts/, run `python p2.py` (needs pandas, numpy, scipy, matplotlib).

The "duration" column is excluded from the model on purpose (known only after the call). Train/test split is by file order (first 70% / last 30%). 
