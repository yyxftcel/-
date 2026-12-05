"""补齐最后 22 条 PR 的变更规模（保守并发，避免撞 60 次/小时上限）。"""
import json
import urllib.request
import concurrent.futures
import subprocess

SRC = "react_prs_full.json"
d = json.load(open(SRC, encoding="utf-8"))
missing = [p for p in d if "additions" not in p["_detail"]]
print(f"待补齐 {len(missing)} 条")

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

# 22 条，分两批，每批 11 条并发，批次间停 2 秒
batch_size = 11
for i in range(0, len(missing), batch_size):
    batch = missing[i:i+batch_size]
    print(f"  批次 {i//batch_size+1}: {len(batch)} 条")
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(fetch, p) for p in batch]
        for fut in concurrent.futures.as_completed(futs):
            num, detail = fut.result()
            for p in d:
                if p["number"] == num:
                    p["_detail"] = detail
                    break
    import time
    time.sleep(2)

ok = sum(1 for p in d if "additions" in p["_detail"])
json.dump(d, open(SRC, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"完成：{ok}/{len(d)} 条含变更规模")
subprocess.run(["python", "gen_pr_report.py"], check=False)
print("报告已更新")
