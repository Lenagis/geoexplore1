import json

courses = [
    {
        "title": "Getting Started with GIS",
        "provider": "Esri Academy",
        "link": "https://www.esri.com/training/catalog/57630436851d31e02a43f010/getting-started-with-gis/",
        "level": "مبتدئ",
        "tags": ["GIS", "Esri", "Intro"]
    },
    {
        "title": "QGIS for Beginners",
        "provider": "Udemy",
        "link": "https://www.udemy.com/course/qgis-for-beginners/",
        "level": "مبتدئ",
        "tags": ["QGIS", "Open Source", "Mapping"]
    },
    {
        "title": "Remote Sensing Fundamentals",
        "provider": "NASA ARSET",
        "link": "https://appliedsciences.nasa.gov/join-mission/training/english/arset",
        "level": "متوسط",
        "tags": ["Remote Sensing", "NASA", "Earth Observation"]
    },
    {
        "title": "Spatial Data Science: The New Frontier in Analytics",
        "provider": "Coursera",
        "link": "https://www.coursera.org/learn/spatial-data-science",
        "level": "متقدم",
        "tags": ["Data Science", "GIS", "Analysis"]
    }
]

with open("training.json", "w", encoding="utf-8") as f:
    json.dump(courses, f, ensure_ascii=False, indent=2)

print("✅ تم إنشاء ملف training.json بنجاح!")
