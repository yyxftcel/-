"""补齐剩余 PR 的变更规模（API 速率限制重置后运行），并重新生成报告。

用法：python resume_pr_details.py
前置：GitHub 未认证 API 速率限制已重置（约每小时 60 次请求额度）。
"""
import json
import urllib.request
import concurrent.futures
import time
import subprocess

SRC = "react_prs_full.json"
OUT = "react_prs_full.json"

d = json.load(open(SRC, encoding="utf-8"))
missing = [p for p in d if "additions" not in p["_detail"]]
print(f"待补齐 {len(missing)} 条，开始并发请求...")

def fetch(pr):
    num = pr["number"]
    url = f"https://api.github.com/repos/facebook/react/pulls/{num}"
    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/vnd.github+json",
        })
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = json.load(resp)
        return num, {
            "additions": data.get("additions"),
            "deletions": data.get("deletions"),
            "changed_files": data.get("changed_files"),
            "commits": data.get("commits"),
        }
    except Exception as e:
        return num, {"error": str(e)[:80]}

# 未认证限额 60 次/小时，保守用 50 并发避免撞墙
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    futs = [ex.submit(fetch, p) for p in missing]
    for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
        num, detail = fut.result()
        for p in d:
            if p["number"] == num:
                p["_detail"] = detail
                break
        if i % 10 == 0:
            print(f"  已完成 {i}/{len(missing)}")

ok = sum(1 for p in d if "additions" in p["_detail"])
json.dump(d, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"补齐完成：{ok}/{len(d)} 条含变更规模")

# 重新生成报告
subprocess.run(["python", "gen_pr_report.py"], check=False)
print("报告已更新：react_pr_report.md")
