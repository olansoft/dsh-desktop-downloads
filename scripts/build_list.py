#!/usr/bin/env python3
"""Build the DSH Desktop download list (markdown table + HTML page).

Enumerates every official GitHub release of deepseek-ai/deepseek-harness,
HEAD-probes the official CDN candidate URLs for each version/platform,
and renders:
  - README.md (table), index.html (web page), data.json (verified files)

Usage: python3 scripts/build_list.py
Run by GitHub Actions hourly; see .github/workflows/update.yml.
Only HEAD requests to download.deepseek.com; never downloads installers.
"""
import concurrent.futures
import datetime
import html
import json
import os
import sys
import urllib.error
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data.json")
MD_OUT = os.path.join(BASE, "README.md")
HTML_OUT = os.path.join(BASE, "index.html")
TARGETS = [("mac-arm64", "dmg"), ("mac-arm64", "zip"),
           ("mac-x64", "dmg"), ("mac-x64", "zip"), ("win-x64", "exe")]
# Desktop test builds that never appeared as GitHub releases.
EXTRA = [{"version": "0.1.7-rc.1.20260924.1", "published_at": "2026-09-24T07:40:15Z",
          "note": "带日期后缀的测试版"}]


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "dsh-desktop-list"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def list_releases():
    # GitHub REST API unauthenticated rate limit is unreliable on shared
    # egress; git ls-remote lists tags without auth or rate limits.
    import subprocess
    out = subprocess.run(
        ["git", "ls-remote", "--tags",
         "https://github.com/deepseek-ai/deepseek-harness.git"],
        capture_output=True, text=True, timeout=60, check=True).stdout
    versions = set()
    for line in out.splitlines():
        ref = line.split("\t")[-1].strip()
        if ref.startswith("refs/tags/dsh-v") and not ref.endswith("^{}"):
            versions.add(ref[len("refs/tags/dsh-v"):])
    return [{"version": v, "published_at": ""} for v in versions]


def version_key(v):
    import re
    m = re.match(r"(\d+)\.(\d+)\.(\d+)(?:-(alpha|beta|rc)\.(\d+))?"
                 r"(?:\.(\d{8})\.(\d+))?", v)
    if not m:
        return (0, 0, 0, 0, 0, 0, 0)
    rank = {None: 3, "alpha": 0, "beta": 1, "rc": 2}[m.group(4)]
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)), rank,
            int(m.group(5) or 0), int(m.group(6) or 0), int(m.group(7) or 0))


def head(url):
    req = urllib.request.Request(url, method="HEAD",
                                 headers={"User-Agent": "dsh-desktop-list"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, resp.headers.get("Content-Length"), \
                resp.headers.get("Last-Modified")
    except urllib.error.HTTPError as e:
        return e.code, None, None
    except Exception:
        return None, None, None


def probe_all(releases):
    jobs = []
    for rel in releases:
        v = rel["version"]
        for arch, ext in TARGETS:
            for sub in ("stable/", ""):
                url = (f"https://download.deepseek.com/dsh-desk/bin/{arch}/{sub}"
                       f"deepseek-harness-{v}-{arch}.{ext}")
                jobs.append((v, arch, ext, bool(sub), url))
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(head, j[4]): j for j in jobs}
        for fut in concurrent.futures.as_completed(futs):
            v, arch, ext, stable, url = futs[fut]
            status, length, modified = fut.result()
            results.setdefault(v, []).append(
                {"arch": arch, "ext": ext, "stable": stable, "url": url,
                 "status": status, "content_length": length,
                 "last_modified": modified})
    for rel in releases:
        rel["files"] = sorted(results.get(rel["version"], []),
                              key=lambda f: (f["arch"], f["ext"], not f["stable"]))
    return releases


def cell(files, arch):
    """Markdown cell: links for one arch, preferring stable/ copies."""
    parts = []
    for ext in ("dmg", "zip", "exe"):
        ok = [f for f in files if f["arch"] == arch and f["ext"] == ext
              and f["status"] == 200]
        if ok:
            parts.append(f"[{ext}]({ok[0]['url']})")
    return " · ".join(parts) if parts else "—"


def note_for(rel):
    ok = [f for f in rel["files"] if f["status"] == 200]
    if not ok:
        base = "无桌面包"
    else:
        stable = any(f["stable"] for f in ok)
        root = any(not f["stable"] for f in ok)
        # mac-x64 never has stable/; judge path style on arm64/win files.
        main = [f for f in ok if f["arch"] != "mac-x64"] or ok
        stable = any(f["stable"] for f in main)
        root = any(not f["stable"] for f in main)
        base = "stable/ 与不带双份" if stable and root else \
            "仅 stable/" if stable else "仅不带 stable/"
    extra = rel.get("note")
    return f"{base}；{extra}" if extra else base


def rel_date(rel):
    """Package date from CDN Last-Modified (earliest ok file), else ''."""
    import email.utils
    dates = []
    for f in rel["files"]:
        if f["status"] == 200 and f.get("last_modified"):
            try:
                dates.append(email.utils.parsedate_to_datetime(
                    f["last_modified"]))
            except Exception:
                pass
    if dates:
        return min(dates).date().isoformat()
    return (rel.get("published_at") or "")[:10]


def render(releases):
    releases = sorted(releases, key=lambda r: version_key(r["version"]),
                      reverse=True)
    today = datetime.date.today().isoformat()
    with_pkg = [r for r in releases
                if any(f["status"] == 200 for f in r["files"])]
    current = with_pkg[0]["version"] if with_pkg else "?"

    rows = []
    for rel in releases:
        date = rel_date(rel)
        rows.append(
            f"| {rel['version']} | {date} | {cell(rel['files'], 'mac-arm64')} "
            f"| {cell(rel['files'], 'mac-x64')} | {cell(rel['files'], 'win-x64')} "
            f"| {note_for(rel)} |")
    table = ("| 版本 | 包日期 | macOS arm64 | macOS x64 | Windows x64 | 说明 |\n"
             "|---|---|---|---|---|---|\n" + "\n".join(rows))

    md = f"""# DeepSeek Harness Desktop 官方下载地址列表

> 只收录 DeepSeek 官方原版（`download.deepseek.com`），不收社区版。
> 主站：https://dsh.olandev.com/ ｜ GitHub 镜像：https://github.com/olansoft/dsh-desktop-downloads
> 最后核查：{today}。共 {len(releases)} 个发行版，其中 {len(with_pkg)} 个有桌面安装包；最新有包版本 {current}。
> 表中链接均为核查时实测 HTTP 200 的直链；新发行版会自动核实后追加。

## 拼接规则

```
https://download.deepseek.com/dsh-desk/bin/<arch>/[stable/]deepseek-harness-<version>-<arch>.<ext>
```

- `mac-arm64`：macOS Apple Silicon，`dmg` 手动安装 / `zip` 自动更新包
- `mac-x64`：macOS Intel，`dmg` / `zip`，仅早期版本（0.2.1 线停更），从无 `stable/` 路径
- `win-x64`：Windows x64，只有 `exe`
- `stable/` 子目录 0.2.2-rc.5 起出现；拼新版本时带与不带两个候选都探，200 的为准。双份并存时表中链接指向 `stable/` 那份。
- 版本号原样填：`0.3.0-rc.3`（带点），早期测试版带日期后缀如 `0.1.7-rc.1.20260924.1`。

更新清单（feeds）：

- macOS Apple Silicon：https://download.deepseek.com/dsh-desk/feeds/mac-arm64/stable-mac.yml
- macOS Intel：https://download.deepseek.com/dsh-desk/feeds/mac-x64/nightly-mac.yml
- Windows：https://download.deepseek.com/dsh-desk/feeds/win-x64/stable.yml

latest 别名（官网下载按钮，指向当前版）：

- https://download.deepseek.com/desktop/dsh-latest-macos-arm64.dmg
- https://download.deepseek.com/desktop/dsh-latest-macos-x64.dmg
- https://download.deepseek.com/desktop/dsh-latest-windows-x64.exe

## 版本列表（新 → 旧）

{table}
"""
    os.makedirs(os.path.dirname(MD_OUT), exist_ok=True)
    with open(MD_OUT, "w", encoding="utf-8") as f:
        f.write(md)

    def hcell(files, arch):
        parts = []
        for ext in ("dmg", "zip", "exe"):
            ok = [x for x in files if x["arch"] == arch and x["ext"] == ext
                  and x["status"] == 200]
            if ok:
                parts.append(f'<a href="{html.escape(ok[0]["url"])}">{ext}</a>')
        return " · ".join(parts) if parts else "—"

    trs = "\n".join(
        f"<tr><td>{html.escape(r['version'])}</td>"
        f"<td>{html.escape(rel_date(r))}</td>"
        f"<td>{hcell(r['files'], 'mac-arm64')}</td>"
        f"<td>{hcell(r['files'], 'mac-x64')}</td>"
        f"<td>{hcell(r['files'], 'win-x64')}</td>"
        f"<td>{html.escape(note_for(r))}</td></tr>"
        for r in releases)
    page = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DeepSeek Harness Desktop 官方下载地址列表</title>
<style>
body{{font-family:system-ui,-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;
margin:2rem auto;max-width:960px;padding:0 1rem;line-height:1.6}}
table{{border-collapse:collapse;width:100%;font-size:.92rem}}
th,td{{border:1px solid #8884;padding:.4rem .6rem;text-align:left;white-space:nowrap}}
th{{background:#8882}} .wrap{{overflow-x:auto}}
input{{padding:.45rem .7rem;width:100%;max-width:340px;margin:1rem 0;border:1px solid #8886;border-radius:6px}}
code{{background:#8882;padding:.1rem .35rem;border-radius:4px;word-break:break-all}}
@media(prefers-color-scheme:dark){{body{{background:#111;color:#eee}}a{{color:#7ab8ff}}}}
</style></head><body>
<h1>DeepSeek Harness Desktop 官方下载地址列表</h1>
<p>只收录 DeepSeek 官方原版（download.deepseek.com），不收社区版。
最后核查：{today}。共 {len(releases)} 个发行版，其中 {len(with_pkg)} 个有桌面安装包；最新有包版本 {current}。
表中链接均为核查时实测可用的直链。</p>
<p>拼接规则：<code>https://download.deepseek.com/dsh-desk/bin/&lt;arch&gt;/[stable/]deepseek-harness-&lt;version&gt;-&lt;arch&gt;.&lt;ext&gt;</code><br>
mac-arm64 = macOS Apple Silicon（dmg 手动安装 / zip 自动更新包）；mac-x64 = macOS Intel（仅早期版本）；
win-x64 = Windows x64（只有 exe）。</p>
<input id="q" type="search" placeholder="筛选版本，如 0.3.0">
<div class="wrap"><table id="t">
<thead><tr><th>版本</th><th>包日期</th><th>macOS arm64</th><th>macOS x64</th><th>Windows x64</th><th>说明</th></tr></thead>
<tbody>
{trs}
</tbody></table></div>
<script>
document.getElementById('q').addEventListener('input',function(){{
  var q=this.value.trim().toLowerCase();
  document.querySelectorAll('#t tbody tr').forEach(function(tr){{
    tr.style.display=tr.textContent.toLowerCase().includes(q)?'':'none';
  }});
}});
</script>
</body></html>
"""
    os.makedirs(os.path.dirname(HTML_OUT), exist_ok=True)
    with open(HTML_OUT, "w", encoding="utf-8") as f:
        f.write(page)
    return len(releases), len(with_pkg), current


def main():
    releases = list_releases()
    known = {r["version"] for r in releases}
    releases += [e for e in EXTRA if e["version"] not in known]
    print(f"releases: {len(releases)}, probing...", flush=True)
    releases = probe_all(releases)
    # Public data.json: only verified (HTTP 200) files.
    public = [{"version": r["version"],
               "files": [{k: f[k] for k in ("arch", "ext", "stable", "url",
                                            "content_length", "last_modified")}
                         for f in r["files"] if f["status"] == 200]}
              for r in releases]
    public.sort(key=lambda r: version_key(r["version"]), reverse=True)
    with open(DATA, "w", encoding="utf-8") as f:
        json.dump(public, f, ensure_ascii=False, indent=1)
    total, with_pkg, current = render(releases)
    print(f"done: {total} releases, {with_pkg} with desktop packages, "
          f"latest {current}")
    print(f"md: {MD_OUT}\nhtml: {HTML_OUT}")


if __name__ == "__main__":
    main()
