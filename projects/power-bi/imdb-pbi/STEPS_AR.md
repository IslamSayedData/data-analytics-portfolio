# دليل البناء خطوة بخطوة: IMDb Movies 1950-2024: Ratings, Genres and Decades Dashboard

المطلوب: Power BI Desktop (مجاني، ويندوز). كل الملفات في فولدر data جاهزة ومنضفة.

## 1) تحميل الداتا
1. افتح Power BI Desktop واضغط **Get data** ثم **Text/CSV**.
2. حمّل الملفات دي واحد واحد: `fact_movies.csv`, `dim_genre.csv`, `dim_decade.csv`.
3. في كل ملف اضغط **Transform Data**، اتأكد إن الأعمدة نوعها صح (التواريخ **Date**، الأرقام **Whole/Decimal number**، النصوص **Text**)، وبعدين **Close & Apply**.

## 2) الموديل (Model view)
اسحب العمود من جدول لجدول عشان تعمل Relationships دي (Many-to-one، اتجاه واحد):
- `dim_genre[movie_id]` ← `fact_movies[movie_id] (set cross-filter direction to Both, or filter by genre through the bridge)`
- `fact_movies[decade]` ← `dim_decade[decade]`

## 3) الـ Measures
1. من **Home > Enter data** اعمل جدول فاضي اسمه `_Measures`.
2. اختار الجدول ده، **New measure**، وانسخ كل measure من ملف `measures.dax` بالترتيب. الأسماء: `Movies`, `Avg Rating`, `Weighted Rating`, `Total Votes`, `Avg Runtime`, `Top Rated Title`, `Movies Share of Total`, `Rating vs Overall`.
3. غيّر Format لكل measure (رقم، عملة، أو نسبة) من **Measure tools**.

## 4) الصفحات (Report view)
### صفحة 1: Overview
- KPI cards: Movies, Avg Rating, Total Votes, Avg Runtime
- Column chart: Avg Rating by dim_decade[decade_label]
- Bar chart: Avg Rating by dim_genre[genre] (genres with at least 200 movies)
- Line chart: Movies by fact_movies[year]
- Slicers: dim_decade[decade_label], dim_genre[genre]
### صفحة 2: Explore movies
- Scatter: runtime_min (x) vs rating (y), size = votes
- Table: title, year, rating, votes (Top N filter 25 by votes)
- Card: Top Rated Title
- Slicer: fact_movies[year] range

## 5) اللمسة الأخيرة
- الألوان: كحلي `#25466e`، أخضر `#3e8a76`، دهبي `#d9a441` (من **View > Themes > Customize current theme**).
- رتّب الـ visuals على شبكة واحدة، عنوان واضح لكل visual، وشيل الـ gridlines الزيادة.
- جرّب كل Slicer وتأكد إن كل الـ visuals بتتغير معاه.
- احفظ الملف `.pbix`، وصدّر كل صفحة كصورة PNG (لقطة شاشة أو File > Export) وابعتها عشان تتحط في صفحة المشروع.
