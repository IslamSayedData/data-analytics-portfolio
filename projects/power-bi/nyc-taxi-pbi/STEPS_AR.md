# مشروع NYC Yellow Taxi: خطوات بناء الـ Dashboard في Power BI Desktop

الملف ده project files: فيه الداتا والـ model والـ DAX والتصميم. ملف الـ .pbix نفسه بتبنيه انت في Power BI Desktop.

## الخطوة 1: الداتا
1. افتح Power BI Desktop > Blank report.
2. Home > Get data > Text/CSV.
3. اختار fact_trips.csv > Load (مش Transform Data).
4. كرر لباقي الملفات: dim_date, dim_hour, dim_zone, dim_payment (كلهم في فولدر data).
5. على اليمين في Fields لازم تشوف 5 جداول. File > Save باسم nyc-taxi.pbix.

## الخطوة 2: Data types
1. من Table view (الأيقونة التانية على الشمال) اتأكد إن dim_date[date] و fact_trips[date] = Date.
2. trips و passengers = Whole number. fare و tips و revenue و miles = Decimal number.
3. hour و zone_id و payment_type = Whole number.

## الخطوة 3: العلاقات (Model view)
لازم تكون 4 علاقات، كلها Many to one و Cross filter direction = Single:
- fact_trips[date] إلى dim_date[date]
- fact_trips[hour] إلى dim_hour[hour]
- fact_trips[zone_id] إلى dim_zone[zone_id]
- fact_trips[payment_type] إلى dim_payment[payment_type]

لو علاقة ناقصة: اسحب العمود من fact_trips وسيبه على نفس العمود في الـ dim. رتب الشكل: الـ fact في النص والـ dims حواليه.

## الخطوة 4: الـ Measures
1. Home > Enter data. سيب عمود واحد فاضي، سمي الجدول _Measures، دوس Load.
2. كليك يمين على _Measures > New measure. الصق measure واحدة في المرة (الكود كله في measures.dax جوه الـ zip) واضغط Enter. المطلوب 8 measures:
   Total Trips, Total Revenue, Avg Fare per Trip, Avg Trip Miles, Tip % (card), Revenue per Mile, Trips Share of Total, Weekend Trip Share.
3. الفورمات من Measure tools:
   - Total Trips: Whole number مع comma.
   - Total Revenue: Currency.
   - Avg Fare per Trip و Revenue per Mile: Currency، 2 decimal.
   - Avg Trip Miles: Decimal 2.
   - Tip % و Trips Share of Total و Weekend Trip Share: Percentage، 1 decimal.

## الخطوة 5: Page 1 اسمها Overview
- 4 Cards: Total Trips, Total Revenue, Avg Fare per Trip, Tip % (card). في صف فوق.
- Line chart: X-axis = dim_date[date] (اختار date مش Date Hierarchy)، Y-axis = Total Trips. العنوان: Trips per day.
- Clustered column chart: X-axis = dim_hour[hour]، Y-axis = Total Trips، Legend = dim_hour[daypart]. العنوان: Trips by hour.
- Donut chart: Legend = dim_payment[payment_name]، Values = Total Trips.
- Slicers: dim_zone[borough] و dim_date[is_weekend].
- التصميم: Cards فوق، الـ line chart تحتهم بعرض كبير، الـ column والـ donut جنب بعض تحت، والـ slicers على الشمال.
- جرب: اختار Manhattan في الـ slicer والأرقام لازم تتغير.

## الخطوة 6: Page 2 اسمها Where and when
- Bar chart: Y-axis = dim_zone[zone]، X-axis = Total Trips. من Filters pane على zone: Filter type = Top N > Top 10 > By value = Total Trips > Apply filter.
- Matrix: Rows = dim_date[day_name]، Columns = dim_hour[daypart]، Values = Total Trips. بعدها Conditional formatting > Background color (Gradient). لو الأيام مترتبة أبجدي: في Table view اختار day_name > Sort by column > weekday_no.
- Scatter chart: X = Avg Trip Miles، Y = Avg Fare per Trip، Values = dim_zone[borough].
- Table: dim_zone[zone] + Total Trips + Revenue per Mile + Trips Share of Total.
- Slicer: dim_payment[payment_name].

## الخطوة 7: الحفظ والـ screenshots
File > Save. بعد كده صدّر screenshot لكل صفحة (Page 1 و Page 2) علشان تتضاف في صفحة المشروع.
