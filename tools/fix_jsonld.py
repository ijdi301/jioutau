#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""修正 JSON-LD @id 衝突與圖文不一致（久淘官網 5 頁）。"""
import io, sys, os

REPL = {
 "index.html": [
  ('"@type": ["SportsActivityLocation", "LocalBusiness"],\n      "@id": "https://jioutau.com/",',
   '"@type": ["SportsActivityLocation", "LocalBusiness"],\n      "@id": "https://jioutau.com/#gym",'),
  ('"@type": "WebSite",\n      "@id": "https://jioutau.com/",',
   '"@type": "WebSite",\n      "@id": "https://jioutau.com/#website",'),
  ('"latitude": 24.7509,\n        "longitude": 121.7502',
   '"latitude": 24.75090,\n        "longitude": 121.75020'),
  ('"@type": "Offer",\n          "name": "入門攀岩體驗課",',
   '"@type": "Service",\n          "name": "入門攀岩體驗課",'),
  ('"image": "https://jioutau.com/images/hero.jpg",',
   '"image": "https://jioutau.com/images/wall.jpg",'),
 ],
 "contact.html": [
  ('"@id": "https://jioutau.com/contact.html",\n      "url": "https://jioutau.com/contact.html",',
   '"@id": "https://jioutau.com/contact.html#webpage",\n      "url": "https://jioutau.com/contact.html",'),
  ('"isPartOf": {"@id": "https://jioutau.com/"}',
   '"isPartOf": {"@id": "https://jioutau.com/#website"}'),
  ('"geo": {"@type": "GeoCoordinates", "latitude": 24.7509, "longitude": 121.7502},',
   '"geo": {"@type": "GeoCoordinates", "latitude": 24.75090, "longitude": 121.75020},'),
 ],
 "gym.html": [
  ('"@type": "WebSite",\n        "@id": "https://jioutau.com/",',
   '"@type": "WebSite",\n        "@id": "https://jioutau.com/#website",'),
  ('"@id": "https://jioutau.com/",\n        "name": "久淘攀岩抱石館-宜蘭店（JT Climbing）",\n        "url": "https://jioutau.com/",\n        "telephone": "+886-986-567-929",',
   '"@id": "https://jioutau.com/#gym",\n        "name": "久淘攀岩抱石館-宜蘭店（JT Climbing）",\n        "url": "https://jioutau.com/",\n        "telephone": "+886-986-567-929",\n        "image": "https://jioutau.com/images/wall.jpg",'),
  ('"name": "場館環境與路線",\n          "item": "https://jioutau.com/gym.html"',
   '"name": "場館環境",\n          "item": "https://jioutau.com/gym.html"'),
 ],
 "beginner.html": [
  ('"@type": "WebSite",\n        "@id": "https://jioutau.com/",',
   '"@type": "WebSite",\n        "@id": "https://jioutau.com/#website",'),
  ('"@id": "https://jioutau.com/",\n        "name": "久淘攀岩抱石館-宜蘭店（JT Climbing）",\n        "url": "https://jioutau.com/",\n        "telephone": "+886-986-567-929",',
   '"@id": "https://jioutau.com/#gym",\n        "name": "久淘攀岩抱石館-宜蘭店（JT Climbing）",\n        "url": "https://jioutau.com/",\n        "telephone": "+886-986-567-929",\n        "image": "https://jioutau.com/images/wall.jpg",'),
  ('"url": "https://jioutau.com/images/wall.jpg"\n      },\n      "about": {',
   '"url": "https://jioutau.com/images/beginner.jpg"\n      },\n      "about": {'),
 ],
 "about.html": [
  ('"@type": "WebSite",\n        "@id": "https://jioutau.com/",',
   '"@type": "WebSite",\n        "@id": "https://jioutau.com/#website",'),
  ('"@id": "https://jioutau.com/",\n        "name": "久淘攀岩抱石館-宜蘭店（JT Climbing）",\n        "url": "https://jioutau.com/",\n        "telephone": "+886-986-567-929",',
   '"@id": "https://jioutau.com/#gym",\n        "name": "久淘攀岩抱石館-宜蘭店（JT Climbing）",\n        "url": "https://jioutau.com/",\n        "telephone": "+886-986-567-929",\n        "image": "https://jioutau.com/images/wall.jpg",'),
 ],
}

root = sys.argv[1] if len(sys.argv) > 1 else "."
fail = 0
for fn, pairs in REPL.items():
    p = os.path.join(root, fn)
    s = io.open(p, encoding="utf-8").read()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            print("FAIL %s: pattern count=%d :: %r" % (fn, n, old[:60]))
            fail += 1
            continue
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8").write(s)
    print("OK %s" % fn)
sys.exit(1 if fail else 0)
