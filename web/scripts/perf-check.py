# -*- coding: utf-8 -*-
import json
import re
import time
import urllib.request
from pathlib import Path

BASE = "http://127.0.0.1:4322"
URLS = ["/", "/colecciones/parcial-domiciliario-visceral/", "/colecciones/"]

def check_url(path: str) -> dict:
    url = BASE + path
    t0 = time.perf_counter()
    with urllib.request.urlopen(url, timeout=60) as r:
        html = r.read().decode("utf-8", "ignore")
    ms = (time.perf_counter() - t0) * 1000
    imgs = re.findall(r'src="([^"]+)"', html)
    preload = re.findall(r'rel="preload"[^>]+href="([^"]+)"', html)
    return {
        "path": path,
        "status": r.status,
        "html_kb": round(len(html) / 1024, 1),
        "ms": round(ms),
        "images_in_html": len(imgs),
        "preload": preload,
        "astro_assets": [i for i in imgs if "/_astro/" in i],
    }


def lighthouse_summary(path: Path) -> dict | None:
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    perf = data["categories"]["performance"]["score"]
    audits = data["audits"]
    return {
        "score": round(perf * 100),
        "lcp_ms": audits.get("largest-contentful-paint", {}).get("numericValue"),
        "fcp_ms": audits.get("first-contentful-paint", {}).get("numericValue"),
        "cls": audits.get("cumulative-layout-shift", {}).get("numericValue"),
        "tbt_ms": audits.get("total-blocking-time", {}).get("numericValue"),
        "speed_index": audits.get("speed-index", {}).get("numericValue"),
    }


def main() -> None:
    print("=== HTTP checks (production preview) ===")
    for u in URLS:
        print(json.dumps(check_url(u), ensure_ascii=False))

    lh = lighthouse_summary(Path(__file__).parent.parent / "lighthouse-home.json")
    if lh:
        print("\n=== Lighthouse (home) ===")
        print(json.dumps(lh, ensure_ascii=False, indent=2))
    else:
        print("\nLighthouse JSON not found")


if __name__ == "__main__":
    main()
