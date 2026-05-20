import json
import os

def load_cookies_safe(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"cookies.json tidak ditemukan: {path}")

    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    fixed = []

    for i, c in enumerate(raw):
        try:
            name = c.get("name")
            value = c.get("value")

            if not name or value is None:
                continue

            if not isinstance(value, str):
                print(f"❌ DROP cookie[{i}] {name} (value bukan string):", type(value))
                continue

            fixed.append({
                "name": name,
                "value": value,
                "domain": ".tiktok.com",
                "path": "/"
            })

        except Exception as e:
            print(f"❌ ERROR cookie[{i}]:", e)

    print(f"✅ Cookies valid: {len(fixed)}")

    return fixed