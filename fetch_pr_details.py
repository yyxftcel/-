"""并发补全 React 开放 PR 的变更规模（additions/deletions/changed_files）"""
import json
import urllib.request
import concurrent.futures
import time

SRC = "react_prs.json"
OUT = "react_prs_full.json"

# 读取抢救出来的 PR 列表（逐条 raw_decode）
s = open(SRC, encoding="utf-8", errors="ignore").read()
dec = json.JSONDecoder()
prs = []
pos = s.find("[") + 1
while True:
    while pos < len(s) and s[pos] in " \n\r\t,":
        pos += 1
    if pos >= len(s) or s[pos] == "]":
        break
    try:
        obj, end = dec.raw_decode(s, pos)
        prs.append(obj)
        pos = end
    except Exception:
        break

print(f"共 {len(prs)} 条 PR，开始并发补全变更规模...")

def fetch_detail(pr):
    num = pr["number"]
    url = f"https://api.github.com/repos/facebook/react/pulls/{num}"
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": "Mozilla/5.0",
                "Accept": "application/vnd.github+json",
            })
            with urllib.request.urlopen(req, timeout=25) as resp:
                d = json.load(resp)
            return num, {
                "additions": d.get("additions"),
                "deletions": d.get("deletions"),
                "changed_files": d.get("changed_files"),
                "commits": d.get("commits"),
            }
        except Exception as e:
            if attempt == 1:
                return num, {"error": str(e)[:80]}
            time.sleep(1)
    return num, {"error": "unknown"}

results = {}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    futures = {ex.submit(fetch_detail, pr): pr["number"] for pr in prs}
    for i, fut in enumerate(concurrent.futures.as_completed(futures), 1):
        num, detail = fut.result()
        results[num] = detail
        if i % 10 == 0:
            print(f"  已完成 {i}/{len(prs)}")

for pr in prs:
    pr["_detail"] = results.get(pr["number"], {})

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(prs, f, ensure_ascii=False, indent=2)

ok = sum(1 for p in prs if "additions" in p["_detail"])
print(f"完成：{ok}/{len(prs)} 条成功补全，结果已写入 {OUT}")
