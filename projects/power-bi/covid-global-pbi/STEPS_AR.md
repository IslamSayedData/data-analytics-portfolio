# دليل البناء خطوة بخطوة: COVID-19 Worldwide 2020-2023: Waves, Regions and Wealth Dashboard

المطلوب: Power BI Desktop (مجاني، ويندوز). كل الملفات في فولدر data جاهزة ومنضفة.

## 1) تحميل الداتا
1. افتح Power BI Desktop واضغط **Get data** ثم **Text/CSV**.
2. حمّل الملفات دي واحد واحد: `fact_covid.csv`, `dim_country.csv`, `dim_date.csv`.
3. في كل ملف اضغط **Transform Data**، اتأكد إن الأعمدة نوعها صح (التواريخ **Date**، الأرقام **Whole/Decimal number**، النصوص **Text**)، وبعدين **Close & Apply**.

## 2) الموديل (Model view)
اسحب العمود من جدول لجدول عشان تعمل Relationships دي (Many-to-one، اتجاه واحد):
- `fact_covid[month]` ← `dim_date[month]`
- `fact_covid[iso_code]` ← `dim_country[iso_code]`

## 3) الـ Measures
1. من **Home > Enter data** اعمل جدول فاضي اسمه `_Measures`.
2. اختار الجدول ده، **New measure**، وانسخ كل measure من ملف `measures.dax` بالترتيب. الأسماء: `Total Cases`, `Total Deaths`, `Crude Fatality %`, `Deaths per Million`, `Cases MoM %`, `Peak Month Cases`, `Max Vaccinated %`, `Cases 3M Avg`.
3. غيّر Format لكل measure (رقم، عملة، أو نسبة) من **Measure tools**.

## 4) الصفحات (Report view)
### صفحة 1: Global picture
- KPI cards: Total Cases, Total Deaths, Crude Fatality %, Max Vaccinated %
- Area chart: Total Cases by dim_date[month]
- Clustered column: Total Deaths by dim_country[continent]
- Filled map: Deaths per Million by country
- Slicers: dim_date[year], dim_country[continent]
### صفحة 2: Country compare
- Bar chart: top 10 dim_country[country] by Deaths per Million
- Line chart: Cases 3M Avg by month for up to five selected countries
- Scatter: dim_country[gdp_per_capita] (x) vs Max Vaccinated % (y), size = population
- Table: country, Total Cases, Total Deaths, Crude Fatality %
- Slicer: dim_country[country] (multi-select, start with Egypt, Saudi Arabia, Morocco, Turkey)

## 5) اللمسة الأخيرة
- الألوان: كحلي `#25466e`، أخضر `#3e8a76`، دهبي `#d9a441` (من **View > Themes > Customize current theme**).
- رتّب الـ visuals على شبكة واحدة، عنوان واضح لكل visual، وشيل الـ gridlines الزيادة.
- جرّب كل Slicer وتأكد إن كل الـ visuals بتتغير معاه.
- احفظ الملف `.pbix`، وصدّر كل صفحة كصورة PNG (لقطة شاشة أو File > Export) وابعتها عشان تتحط في صفحة المشروع.
