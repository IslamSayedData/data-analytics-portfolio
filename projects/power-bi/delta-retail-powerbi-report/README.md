# Delta Retail — Power BI Project (PBIP)

**مشروع تدريبي للبورتفوليو — بيانات تجريبية مولّدة للتعلّم (مش بيانات شركة حقيقية).**
**Portfolio training project — synthetic dataset, created for learning.**

---

## ما الموجود هنا / What is in this folder

`Delta_Retail_PowerBI/` is a complete **Power BI Project (PBIP)** — the format
Power BI Desktop uses to save a report + semantic model as editable files:

```
Delta_Retail_PowerBI/
├── Delta_Retail.pbip                  ← open THIS in Power BI Desktop
├── Delta_Retail.SemanticModel/        ← the data model (TMDL)
│   └── definition/
│       ├── database.tmdl / model.tmdl
│       ├── expressions.tmdl           ← DataPath parameter (edit this)
│       ├── relationships.tmdl         ← 4 relationships (star schema)
│       └── tables/                    ← Sales, Orders, Customers, Products, Date
├── Delta_Retail.Report/               ← the report (PBIR)
│   └── definition/
│       ├── report.json / version.json
│       └── pages/                     ← 3 pages, 19 visuals
└── data/                              ← the CSV files the model loads
```

## التشغيل / How to open it

### بالعربي
1. نزّل **Power BI Desktop** المجاني من متجر Microsoft لو مش موجود عندك.
2. انسخ فولدر `data` في مكان ثابت عندك (مثلًا `C:\DeltaRetail\data`).
3. افتح ملف `Delta_Retail.pbip`.
4. لو ظهر تحذير عن مصدر البيانات: من **Transform data → Edit Parameters** (أو
   File → Options → Data source settings) غيّر معامل **DataPath** لمسار فولدر
   `data` عندك، وبعدين اعمل **Refresh**.
5. التقرير فيه ٣ صفحات: Overview وProducts وRegions & Customers.

### English
1. Install the free **Power BI Desktop** from the Microsoft Store.
2. Copy the `data` folder to a stable location (e.g. `C:\DeltaRetail\data`).
3. Open `Delta_Retail.pbip`.
4. Set the **DataPath** parameter (Transform data → Edit Parameters) to your
   `data` folder, then **Refresh**.
5. The report has 3 pages: Overview, Products, Regions & Customers.

## النموذج / The semantic model

Star schema over 5 tables:

```
                Products
                    |
Date — Orders — Sales (fact)
              |
           Customers
```

- **Sales** (fact): quantity, unit price, discount, sales, cost, profit per order line.
- **Orders / Customers / Products**: dimensions with channel, geography, segment, category.
- **Date**: calculated table (`CALENDARAUTO`) with Year, Month, YearMonth.
- **11 DAX measures**: Total Sales, Total Profit, Profit Margin %, Total Orders,
  Avg Order Value, Units Sold, Total Customers, Avg Discount, Sales LY,
  Sales YoY %, Sales YTD.

## التقرير / The report

| Page | Visuals |
|---|---|
| Overview | 4 KPI cards, monthly trend (line), sales by channel (donut), by category, by governorate |
| Products | Units/avg-discount cards, category slicer, sub-category chart, profit by product, product detail table |
| Regions & Customers | Customer/AOV cards, channel slicer, governorate chart, segment chart, customer detail table |

## ملاحظات مهمة / Notes

- Built in the open, documented **PBIP (TMDL + PBIR)** formats; every report
  JSON file validates against Microsoft's published schemas. If Desktop flags
  anything on open, the fix is usually one line in the named file — and every
  measure, query and layout decision is visible in plain text, which is itself
  part of the learning value.
- Honest provenance: the dataset is synthetic; describe it that way in
  interviews ("training project on a synthetic retail dataset").
