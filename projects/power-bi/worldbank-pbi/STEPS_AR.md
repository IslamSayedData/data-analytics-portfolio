# دليل البناء خطوة بخطوة: World Development Indicators: Egypt vs the World Dashboard

المطلوب: Power BI Desktop (مجاني، ويندوز). كل الملفات في فولدر data جاهزة ومنضفة.

## 1) تحميل الداتا
1. افتح Power BI Desktop واضغط **Get data** ثم **Text/CSV**.
2. حمّل الملفات دي واحد واحد: `fact_indicators.csv`, `dim_country.csv`, `dim_year.csv`.
3. في كل ملف اضغط **Transform Data**، اتأكد إن الأعمدة نوعها صح (التواريخ **Date**، الأرقام **Whole/Decimal number**، النصوص **Text**)، وبعدين **Close & Apply**.

## 2) الموديل (Model view)
اسحب العمود من جدول لجدول عشان تعمل Relationships دي (Many-to-one، اتجاه واحد):
- `fact_indicators[iso3]` ← `dim_country[iso3]`
- `fact_indicators[year]` ← `dim_year[year]`

## 3) الـ Measures
1. من **Home > Enter data** اعمل جدول فاضي اسمه `_Measures`.
2. اختار الجدول ده، **New measure**، وانسخ كل measure من ملف `measures.dax` بالترتيب. الأسماء: `Avg GDP per Capita`, `Avg Life Expectancy`, `Avg Unemployment %`, `Avg Internet Users %`, `Total Population`, `GDP pc Growth % (YoY)`, `Egypt GDP pc`, `Gap to Egypt`.
3. غيّر Format لكل measure (رقم، عملة، أو نسبة) من **Measure tools**.

## 4) الصفحات (Report view)
### صفحة 1: Egypt in context
- KPI cards: Egypt GDP pc, Avg Life Expectancy, Avg Internet Users %, Avg Unemployment %
- Line chart: Avg GDP per Capita by dim_year[year] for Egypt and up to four selected peers
- Bar chart: Gap to Egypt by dim_country[country] for the selected year
- Slicers: dim_country[region], dim_country[income_group], dim_year[year]
### صفحة 2: Global relationships
- Scatter: Avg GDP per Capita (x, log scale) vs Avg Life Expectancy (y), size = Total Population, colour = region
- Column chart: Avg Internet Users % by income_group
- Table: country, GDP pc, life expectancy, unemployment, internet users
- Slicer: dim_year[year] (single select, default 2022)

## 5) اللمسة الأخيرة
- الألوان: كحلي `#25466e`، أخضر `#3e8a76`، دهبي `#d9a441` (من **View > Themes > Customize current theme**).
- رتّب الـ visuals على شبكة واحدة، عنوان واضح لكل visual، وشيل الـ gridlines الزيادة.
- جرّب كل Slicer وتأكد إن كل الـ visuals بتتغير معاه.
- احفظ الملف `.pbix`، وصدّر كل صفحة كصورة PNG (لقطة شاشة أو File > Export) وابعتها عشان تتحط في صفحة المشروع.
