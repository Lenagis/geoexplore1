import json

# كلمات مفتاحية نركز عليها
keywords = [
    "GIS", "geography", "remote sensing", "cartography",
    "urban planning", "transportation", "hydrology", "climate",
    "mapping", "geospatial", "environment", "topography",
    "نظم المعلومات الجغرافية", "الجغرافيا", "الاستشعار عن بعد",
    "التخطيط العمراني", "النقل", "الهيدرولوجيا", "المناخ",
    "رسم الخرائط", "التحليل المكاني", "البيئة", "الطبوغرافيا"
]

# تحميل البيانات من ملف JSON
with open("publications.json", "r", encoding="utf-8") as f:
    publications = json.load(f)

filtered = []
for pub in publications:
    title = pub.get("title", "").strip()
    if not title:
        continue  # استبعد اللي بدون عنوان

    # نشوف إذا العنوان يحتوي كلمة من الكلمات المفتاحية
    if any(kw.lower() in title.lower() for kw in keywords):
        filtered.append(pub)

# حفظ النتائج بعد التصفية
with open("publications_filtered.json", "w", encoding="utf-8") as f:
    json.dump(filtered, f, ensure_ascii=False, indent=2)

print(f"تم الاحتفاظ بـ {len(filtered)} من الأبحاث بعد التصفية")
