#!/usr/bin/env python3
"""data.json 내용을 index.html의 <script id="seed"> 블록에 그대로 주입합니다.

- 배포본은 index.html이 fetch('data.json')으로 매일 아침 최신 데이터를 읽습니다.
- 이 스크립트는 '서버 없이 index.html을 직접 열었을 때' 보여 줄 시드 사본을 data.json과
  항상 같게 맞춰 두기 위한 것입니다. data.json을 고친 뒤 한 번 실행하면 됩니다.
    python3 build_seed.py
"""
import json
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent
data = json.loads((BASE / "data.json").read_text(encoding="utf-8"))
seed = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

html_path = BASE / "index.html"
html = html_path.read_text(encoding="utf-8")
new, count = re.subn(
    r'(<script id="seed" type="application/json">).*?(</script>)',
    lambda m: m.group(1) + seed + m.group(2),
    html,
    count=1,
    flags=re.S,
)
if count != 1:
    raise SystemExit("seed 블록을 찾지 못했습니다.")
html_path.write_text(new, encoding="utf-8")
print(f"seed 주입 완료 · {len(seed):,} bytes")
