import requests
import json

keywords = [
    "GIS", "Remote Sensing", "Geographic Information Systems",
    "نظم المعلومات الجغرافية", "الاستشعار عن بعد", "التحليل المكاني",
    "Urban Planning", "Sustainable Development", "التخطيط العمراني",
    "التنمية المستدامة", "النقل الحضري", "التغيرات البيئية",
    "Hydrology GIS", "Climate Change GIS", "التحليل الهيدرولوجي",
    "تغير المناخ"
]

def get_crossref(query, max_results=50):
    url = "https://api.crossref.org/works"
    params = {"query": query, "rows": max_results}
    try:
        r = requests.get(url, params=params, timeout=20)
        r.raise_for_status()
        data = r.json()
        results = []
        for item in data["message"]["items"]:
            results.append({
                "title": item.get("title", [""])[0],
                "author": ", ".join([a.get("family", "") for a in item.get("author", []) if "family" in a]),
                "year": item.get("issued", {}).get("date-parts", [[None]])[0][0],
                "link": item.get("URL", ""),
                "source": "CrossRef"
            })
        return results
    except Exception as e:
        return [{"error": str(e)}]

def get_semanticscholar(query, max_results=50):
    url = "https://api.semanticscholar.org/graph/v1/paper/search"
    params = {"query": query, "limit": max_results, "fields": "title,authors,year,url"}
    try:
        r = requests.get(url, params=params, timeout=20)
        r.raise_for_status()
        data = r.json()
        results = []
        for item in data.get("data", []):
            results.append({
                "title": item.get("title", ""),
                "author": ", ".join([a.get("name", "") for a in item.get("authors", [])]),
                "year": item.get("year", ""),
                "link": item.get("url", ""),
                "source": "Semantic Scholar"
            })
        return results
    except Exception as e:
        return [{"error": str(e)}]

all_results = []
for kw in keywords:
    print(f"⏳ جاري سحب الأبحاث عن: {kw} ...")
    crossref = get_crossref(kw, max_results=100)   
    semantic = get_semanticscholar(kw, max_results=100)  
    all_results.extend(crossref)
    all_results.extend(semantic)

with open("publications.json", "w", encoding="utf-8") as f:
    json.dump(all_results, f, ensure_ascii=False, indent=2)

print("✅ تم سحب الأبحاث وحفظها في ملف publications.json")
