"""用公开数据更新主页，仅依赖 Python 标准库。"""
from collections import Counter
from html import escape, unescape
import json
from pathlib import Path
import re
from urllib.parse import quote
from urllib.request import urlopen
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BLOG = "https://ariesoxo.github.io/"


def fetch(url):
    with urlopen(url, timeout=25) as response:
        return response.read()


def recent_posts():
    entries = ET.fromstring(fetch(BLOG + "feed.xml")).findall("{*}entry")
    lines = []
    for item in entries[:5]:
        title = " ".join(unescape(item.findtext("{*}title")).split())
        title = re.sub(r"([\\\[\]*_])", r"\\\1", escape(title, quote=False))
        link = item.find("{*}link").attrib["href"]
        if not link.startswith(BLOG) or not title:
            raise ValueError("订阅源中的文章地址或标题异常")
        lines.append(f"- [{title}]({quote(link, safe=':/%-._~')})")
    if not lines:
        raise ValueError("订阅源为空，保留旧列表")
    return "\n".join(lines)


def repositories():
    page = 1
    while True:
        data = json.loads(fetch(
            f"https://api.github.com/users/AriesOxO/repos?per_page=100&page={page}"))
        yield from (r for r in data if not r["fork"] and not r["private"])
        if len(data) < 100:
            return
        page += 1


def stats(repos):
    langs = Counter(r["language"] for r in repos if r["language"])
    if not langs:
        raise ValueError("未获取到仓库语言")
    stars = sum(r["stargazers_count"] for r in repos)
    summary = f"{len(repos)} 个非 Fork 公开仓库 · {stars} 个 Star"
    top = sorted(langs.items(), key=lambda pair: (-pair[1], pair[0]))
    alt = "按仓库主要语言计数，" + "，".join(f"{k} {v}" for k, v in top)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 {52+len(top)*33}" width="520">',
           f'<title>{escape(alt)}</title>',
           '<style>text{font:16px system-ui,sans-serif;fill:#24292f}'
           '@media(prefers-color-scheme:dark){text{fill:#e6edf3}}</style>',
           '<text x="8" y="24">主要语言 · 按仓库数量排名</text>']
    for i, (lang, count) in enumerate(top):
        y = 48 + 33*i
        svg.extend([f'<text x="8" y="{y+12}">{escape(lang)}</text>',
                    f'<rect x="150" y="{y}" width="318" height="13" rx="6" fill="#8797ac" opacity=".2"/>',
                    f'<rect x="150" y="{y}" width="{318*count/top[0][1]:.1f}" height="13" rx="6" fill="#159889"/>',
                    f'<text x="482" y="{y+12}">{count}</text>'])
    svg.append("</svg>")
    return f"**{summary}**\n\n![{alt}](./stats.svg)", "\n".join(svg) + "\n"


def update():
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf8")
    card, svg = stats(list(repositories()))
    for key, body in [("posts", recent_posts()), ("stats", card)]:
        start, end = f"<!-- {key}:start -->", f"<!-- {key}:end -->"
        if text.count(start) != 1 or text.count(end) != 1 or text.index(start) > text.index(end):
            raise ValueError(f"请检查 {key} 标记")
        text = text.split(start)[0] + start + "\n" + body + "\n" + end + text.split(end)[1]
    ET.fromstring(svg)
    (ROOT / "stats.svg").write_text(svg, encoding="utf8", newline="\n")
    readme.write_text(text, encoding="utf8", newline="\n")


if __name__ == "__main__":
    update()
