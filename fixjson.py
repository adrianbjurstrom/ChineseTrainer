import json
import re
from pypinyin import pinyin, Style

with open("input.json", "r", encoding="utf-8") as f:
    raw_data = json.load(f)

for entry in raw_data["data"]:
    hanzi = entry["hanzi"]
    marked = pinyin(hanzi, style=Style.TONE)
    numbered = pinyin(hanzi, style=Style.TONE3)

    spaced_pinyin = " ".join(s[0] for s in marked)
    tone_list = []
    for s in numbered:
        # find the digit inside the pinyin string
        match = re.search(r"(\d)", s[0])
        if match:
            tone_list.append(match.group(1))
        else:
            tone_list.append("5") # neutral tone fallback

    entry["pinyin"] = spaced_pinyin
    entry["tones"] = " ".join(tone_list)

with open("output.json", "w", encoding="utf-8") as f:
    json.dump(raw_data, f, ensure_ascii=False, indent=2)