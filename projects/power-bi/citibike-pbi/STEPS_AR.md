# دليل البناء خطوة بخطوة: Citi Bike Jersey City October 2024: Demand and Stations Dashboard

المطلوب: Power BI Desktop (مجاني، ويندوز). كل الملفات في فولدر data جاهزة ومنضفة.

## 1) تحميل الداتا
1. افتح Power BI Desktop واضغط **Get data** ثم **Text/CSV**.
2. حمّل الملفات دي واحد واحد: `fact_trips.csv`, `dim_date.csv`, `dim_station.csv`, `dim_rider.csv`.
3. في كل ملف اضغط **Transform Data**، اتأكد إن الأعمدة نوعها صح (التواريخ **Date**، الأرقام **Whole/Decimal number**، النصوص **Text**)، وبعدين **Close & Apply**.

## 2) الموديل (Model view)
اسحب العمود من جدول لجدول عشان تعمل Relationships دي (Many-to-one، اتجاه واحد):
- `fact_trips[date]` ← `dim_date[date]`
- `fact_trips[station]` ← `dim_station[station]`
- `fact_trips[rider_type]` ← `dim_rider[rider_type]`

## 3) الـ Measures
1. من **Home > Enter data** اعمل جدول فاضي اسمه `_Measures`.
2. اختار الجدول ده، **New measure**، وانسخ كل measure من ملف `measures.dax` بالترتيب. الأسماء: `Total Trips`, `Total Minutes`, `Avg Trip Minutes`, `Member Share`, `Weekend Share`, `E-bike Share`, `Peak Hour Trips`, `Trips 7D Avg`.
3. غيّر Format لكل measure (رقم، عملة، أو نسبة) من **Measure tools**.

## 4) الصفحات (Report view)
### صفحة 1: Demand
- KPI cards: Total Trips, Avg Trip Minutes, Member Share, E-bike Share
- Line chart: Total Trips and Trips 7D Avg by dim_date[date]
- Line chart: Total Trips by fact_trips[hour], legend dim_rider[rider_type]
- Slicers: dim_date[is_weekend], fact_trips[bike_type]
### صفحة 2: Stations
- Map: bubbles at dim_station[lat], dim_station[lng], size = Total Trips
- Bar chart: top 10 dim_station[station] by Total Trips
- Table: station, Total Trips, Avg Trip Minutes, Member Share
- Slicer: dim_rider[rider_type]

## 5) اللمسة الأخيرة
- الألوان: كحلي `#25466e`، أخضر `#3e8a76`، دهبي `#d9a441` (من **View > Themes > Customize current theme**).
- رتّب الـ visuals على شبكة واحدة، عنوان واضح لكل visual، وشيل الـ gridlines الزيادة.
- جرّب كل Slicer وتأكد إن كل الـ visuals بتتغير معاه.
- احفظ الملف `.pbix`، وصدّر كل صفحة كصورة PNG (لقطة شاشة أو File > Export) وابعتها عشان تتحط في صفحة المشروع.
