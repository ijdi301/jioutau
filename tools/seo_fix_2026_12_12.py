#!/usr/bin/env python3
# 一次性 SEO/GEO 修復腳本（2026-12-12）。執行後會自我刪除。
# trigger: 2026-12-12T12:40+08:00
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = "2026-12-12"
BRAND = "久淘攀岩抱石館-宜蘭店（JT Climbing）"
PAGES8 = ["index.html","gym.html","beginner.html","courses.html","faq.html","contact.html","grasp.html","about.html"]
changed = []

def rd(p):
    with open(os.path.join(ROOT,p),encoding="utf-8") as f: return f.read()
def wr(p,s):
    with open(os.path.join(ROOT,p),"w",encoding="utf-8") as f: f.write(s)

# 1 robots.txt
p="robots.txt"; s=rd(p); n=s.replace("（JT Climbing)","（JT Climbing）")
if n!=s: wr(p,n); changed.append(p)

# 2 styles.css 手機表格
p="styles.css"; s=rd(p)
MARK="/* ===== 手機版表格：390px 不再橫向溢出（2026-12-12 新增，僅影響 <=480px） ===== */"
if MARK not in s:
    s=s.rstrip()+"\n\n"+MARK+"\n@media(max-width:480px){\n  .table-scroll{overflow-x:visible}\n  .table-scroll table{min-width:0;width:100%;font-size:14.5px;table-layout:fixed}\n  .table-scroll thead th{white-space:normal;padding:11px 10px;font-size:13.5px;line-height:1.5}\n  .table-scroll tbody td{padding:11px 10px;word-break:break-word;overflow-wrap:anywhere;line-height:1.7}\n  .table-scroll td.price{white-space:normal}\n}\n"
    wr(p,s); changed.append(p)

# 3 sitemap lastmod
p="sitemap.xml"; s=rd(p); n=re.sub(r"<lastmod>[^<]*</lastmod>","<lastmod>"+TODAY+"</lastmod>",s)
if n!=s: wr(p,n); changed.append(p)

# 4 地址統一
REPL=[("📍 宜蘭市健康路三段 66 號","📍 宜蘭縣宜蘭市健康路三段 66 號"),
("我們位於宜蘭市健康路三段 66 號（原馬西的店）","我們位於宜蘭縣宜蘭市健康路三段 66 號（原馬西的店）"),
("聯絡與交通｜宜蘭市健康路三段66號・近新月廣場","聯絡與交通｜宜蘭縣宜蘭市健康路三段66號・近新月廣場"),
("久淘攀岩抱石館-宜蘭店，宜蘭市健康路三段 66 號）","久淘攀岩抱石館-宜蘭店，宜蘭縣宜蘭市健康路三段 66 號）")]
for p in PAGES8:
    s=rd(p); o=s
    for a,b in REPL: s=s.replace(a,b)
    if s!=o: wr(p,s); changed.append(p)

# 5 JSON-LD
PUBLISHER={"@type":["SportsActivityLocation","LocalBusiness"],"@id":"https://jioutau.com/","name":BRAND,"url":"https://jioutau.com/","telephone":"+886-986-567-929","address":{"@type":"PostalAddress","streetAddress":"健康路三段66號","addressLocality":"宜蘭市","addressRegion":"宜蘭縣","postalCode":"260","addressCountry":"TW"}}

def page(ptype,url,name,desc,image,about_name,about_desc,crumbs):
    g=[{"@type":ptype,"@id":url+"#webpage","url":url,"name":name,"description":desc,"inLanguage":"zh-Hant",
        "isPartOf":{"@type":"WebSite","@id":"https://jioutau.com/","url":"https://jioutau.com/","name":BRAND+" 官方網站"},
        "publisher":PUBLISHER,"primaryImageOfPage":{"@type":"ImageObject","url":image},
        "about":{"@type":"Thing","name":about_name,"description":about_desc}},
       {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(crumbs)]}]
    return json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False,indent=2)

PAGES={
"gym.html":page("CollectionPage","https://jioutau.com/gym.html","宜蘭室內攀岩場地｜場館環境與路線｜"+BRAND,
 "以抱石為主的室內攀岩空間，多角度岩牆、厚軟落地墊與定期更換的路線。V 難度分級一次看懂，找到適合自己的路線。",
 "https://jioutau.com/images/wall.jpg",
 "久淘攀岩抱石館-宜蘭店（JT Climbing）場館環境與攀岩路線",
 "宜蘭市區以抱石攀岩為主的室內攀岩館，設有多角度岩牆、厚軟落地墊與定期更換的路線，並以 V 難度分級標示，方便新手與進階攀岩者挑選適合自己的路線。",
 [("首頁","https://jioutau.com/"),("場館環境與路線","https://jioutau.com/gym.html")]),
"beginner.html":page("WebPage","https://jioutau.com/beginner.html","宜蘭新手攀岩入門指南｜抱石是什麼？第一次來要準備什麼",
 "第一次攀岩該穿什麼？抱石和上攀有什麼不同？一次看懂抱石規則、著裝建議與安全須知，第一次到宜蘭攀岩就上手。",
 "https://jioutau.com/images/wall.jpg",
 "抱石攀岩入門知識與第一次到館的準備事項",
 "說明抱石與上攀的差異、第一次到久淘攀岩抱石館-宜蘭店（JT Climbing）的流程、著裝與攜帶物品建議、安全須知，以及帶小朋友同行需要注意的事項。",
 [("首頁","https://jioutau.com/"),("新手入門","https://jioutau.com/beginner.html")]),
"about.html":page("AboutPage","https://jioutau.com/about.html","關於久淘攀岩抱石館｜從冬山到宜蘭市，讓更多人認識攀岩",
 "2022 年 7 月從冬山遷到宜蘭市，館長陳信豪與團隊持續以課程與競賽推廣在地攀岩運動，曾參與體育署「運動 i 台灣」推廣班。",
 "https://jioutau.com/images/wall.jpg",
 "久淘攀岩抱石館-宜蘭店（JT Climbing）的品牌沿革與團隊",
 "久淘攀岩抱石館-宜蘭店（JT Climbing）自冬山起家，2022 年 7 月遷至宜蘭市，由館長陳信豪與教練團隊持續以課程、競賽與推廣班推動宜蘭在地攀岩運動。",
 [("首頁","https://jioutau.com/"),("關於久淘","https://jioutau.com/about.html")]),
}

for fname,payload in PAGES.items():
    p=fname; s=rd(p)
    if '"@id": "https://jioutau.com/'+fname+'#webpage"' in s:
        continue
    block='<script type="application/ld+json">\n'+payload+'\n</script>\n'
    if s.count("</head>")!=1:
        raise SystemExit("head count != 1 in "+fname)
    s=s.replace("</head>",block+"</head>")
    wr(p,s); changed.append(p)

# 6 驗證
for f in PAGES8:
    s=rd(f)
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
        json.loads(b)

# 7 自我刪除
for f in ["tools/seo_fix_2026_12_12.py",".github/workflows/seo-fix-2026-12-12.yml"]:
    fp=os.path.join(ROOT,f)
    if os.path.exists(fp): os.remove(fp)

print("CHANGED:", ", ".join(sorted(set(changed))))
