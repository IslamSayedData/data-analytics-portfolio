# دليل البناء خطوة بخطوة: World Electricity Mix: Renewables Transition Dashboard

المطلوب: Power BI Desktop (مجاني، ويندوز). كل الملفات في فولدر data جاهزة ومنضفة.

## 1) تحميل الداتا
1. افتح Power BI Desktop واضغط **Get data** ثم **Text/CSV**.
2. حمّل الملفات دي واحد واحد: `fact_energy.csv`, `dim_country.csv`, `dim_year.csv`.
3. في كل ملف اضغط **Transform Data**، اتأكد إن الأعمدة نوعها صح (التواريخ **Date**، الأرقام **Whole/Decimal number**، النصوص **Text**)، وبعدين **Close & Apply**.

## 2) الموديل (Model view)
اسحب العمود من جدول لجدول عشان تعمل Relationships دي (Many-to-one، اتجاه واحد):
- `fact_energy[iso_code]` ← `dim_country[iso_code]`
- `fact_energy[year]` ← `dim_year[year]`

## 3) الـ Measures
1. من **Home > Enter data** اعمل جدول فاضي اسمه `_Measures`.
2. اختار الجدول ده، **New measure**، وانسخ كل measure من ملف `measures.dax` بالترتيب. الأسماء: `Total Generation TWh`, `Renewables Share %`, `Fossil Share %`, `Solar Share %`, `Wind Share %`, `Renewables TWh`, `Renewables Change (pp YoY)`, `Carbon Intensity`.
3. غيّر Format لكل measure (رقم، عملة، أو نسبة) من **Measure tools**.

## 4) الصفحات (Report view)
### صفحة 1: World mix
- KPI cards: Total Generation TWh, Renewables Share %, Fossil Share %, Carbon Intensity
- Stacked area: Total Generation TWh by year split by source (use the share measures)
- Line chart: Renewables Share % by dim_year[year]
- Slicer: dim_country[country], dim_year[year]
### صفحة 2: Country compare
- Bar chart: top 15 countries by Renewables Share % for the selected year (filter Total Generation TWh above 100)
- Scatter: Total Generation TWh (x, log) vs Carbon Intensity (y) by country
- Line chart: Renewables Share % for Egypt, Morocco, Saudi Arabia, Turkey
- Table: country, Total Generation TWh, Renewables Share %, Solar Share %

## 5) اللمسة الأخيرة
- الألوان: كحلي `#25466e`، أخضر `#3e8a76`، دهبي `#d9a441` (من **View > Themes > Customize current theme**).
- رتّب الـ visuals على شبكة واحدة، عنوان واضح لكل visual، وشيل الـ gridlines الزيادة.
- جرّب كل Slicer وتأكد إن كل الـ visuals بتتغير معاه.
- احفظ الملف `.pbix`، وصدّر كل صفحة كصورة PNG (لقطة شاشة أو File > Export) وابعتها عشان تتحط في صفحة المشروع.
