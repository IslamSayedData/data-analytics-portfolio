# Step-by-step instructions: Citi Bike Jersey City October 2024: Demand and Stations Dashboard

1. Open Power BI Desktop and choose Get data > Text/CSV. Load every CSV from the data folder (one query per file).
2. In Power Query check each column type (dates as Date, numbers as Whole or Decimal number) then Close and Apply.
3. Open Model view and create the relationships listed in MODEL.md. Keep them single direction, many-to-one.
4. Mark the date table as a date table (Table tools > Mark as date table) if the project has one.
5. Create an empty table named _Measures (Home > Enter data), then add each measure from measures.dax (New measure).
6. Build the pages as described in REPORT_SPEC.md: add the visuals in order, apply the same theme colours (navy #25466e, green #3e8a76, gold #d9a441).
7. Add slicers for the fields named in the spec and check that every visual responds to them.
8. Save as a .pbix, export each page as PNG (File > Export or a screenshot) and add them to the portfolio page.
