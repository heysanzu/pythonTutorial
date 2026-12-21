#!/usr/bin/env python3
"""Collect headlines from a few Python and machine learning feeds into docs/news.json."""
import html
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "docs" / "news.json"

FEEDS = [
    ("Real Python", "https://realpython.com/atom.xml"),
    ("PyCoder's Weekly", "https://pycoders.com/feed"),
    ("Python Insider", "https://blog.python.org/feeds/posts/default"),
    ("Python Software Foundation", "https://pyfound.blogspot.com/feeds/posts/default"),
    ("Planet Python", "https://planetpython.org/rss20.xml"),
    ("Hugging Face", "https://huggingface.co/blog/feed.xml"),
    ("Hacker News: Python", "https://hnrss.org/newest?q=python&points=100"),
    ("Hacker News: ML", "https://hnrss.org/newest?q=machine+learning&points=150"),
]

PER_SOURCE = 12
TOTAL = 80
SUMMARY_LENGTH = 170


def local(tag):
    return tag.rsplit("}", 1)[-1]


def child_text(node, *names):
    for child in node:
        if local(child.tag) in names and (child.text or "").strip():
            return child.text.strip()
    return ""


def clean(text):
    text = re.sub(r"<[^>]+>", " ", html.unescape(text or ""))
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def shorten(text, limit):
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0].rstrip(".,;:") + "..."


def parse_date(value):
    if not value:
        return None
    try:
        parsed = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def entry_link(node):
    for child in node:
        if local(child.tag) == "link":
            href = child.attrib.get("href")
            if href and child.attrib.get("rel", "alternate") == "alternate":
                return href
            if (child.text or "").strip():
                return child.text.strip()
    return ""


def parse_feed(xml_text, source):
    root = ET.fromstring(xml_text)
    entries = [n for n in root.iter() if local(n.tag) in ("item", "entry")]
    items = []
    for node in entries[:PER_SOURCE]:
        title = clean(child_text(node, "title"))
        link = entry_link(node)
        date = parse_date(child_text(node, "pubDate", "published", "updated", "date"))
        if not (title and link.startswith("http") and date):
            continue
        summary = shorten(clean(child_text(node, "description", "summary", "content")), SUMMARY_LENGTH)
        items.append({
            "title": title,
            "link": link,
            "source": source,
            "date": date.isoformat(),
            "summary": "" if summary.lower() == title.lower() else summary,
        })
    return items


def download(url):
    request = urllib.request.Request(url, headers={"User-Agent": "pythonTutorial-news/1.0 (+https://github.com/heysanzu/pythonTutorial)"})
    with urllib.request.urlopen(request, timeout=25) as response:
        return response.read().decode("utf-8", errors="replace")


def main():
    collected = []
    for source, url in FEEDS:
        try:
            items = parse_feed(download(url), source)
            print(f"{source}: {len(items)} items")
            collected.extend(items)
        except Exception as error:
            print(f"{source}: skipped ({error})", file=sys.stderr)

    seen, unique = set(), []
    for item in sorted(collected, key=lambda i: i["date"], reverse=True):
        if item["link"] not in seen:
            seen.add(item["link"])
            unique.append(item)

    if not unique:
        print("No items fetched, keeping the existing news.json")
        return

    payload = {"updated": datetime.now(timezone.utc).isoformat(timespec="seconds"), "items": unique[:TOTAL]}
    OUTPUT.write_text(json.dumps(payload, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(payload['items'])} items")


if __name__ == "__main__":
    main()
