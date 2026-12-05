#!/usr/bin/env python3
"""Rewrite the README feed section from YouTube + Medium RSS (stdlib only).

Reads README.md and replaces the content between
    <!-- feed:start --> and <!-- feed:end -->
with the latest items:
  - Dead End YouTube channel: latest 3 videos (title, link, date)
  - Medium @jineshgoud67: latest 3 posts (title, link, date)

Rules (Simon Willison style, but safe):
  - If EITHER feed fails to fetch/parse or comes back empty, the
    previous section content is kept untouched and the script exits 0.
  - If the README has no feed markers, nothing is changed, exit 0.
  - The file is only rewritten when the new content differs, so the
    workflow does not create empty commits.
  - Never wipes the section, never breaks the build.
"""

import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

YT_FEED = (
    "https://www.youtube.com/feeds/videos.xml"
    "?channel_id=UCIimumOc12vZUhQ6v9mx2kA"
)
MEDIUM_FEED = "https://medium.com/feed/@jineshgoud67"

ATOM = "{http://www.w3.org/2005/Atom}"
UA = {"User-Agent": "jineshgoud-profile-feed (python-stdlib)"}

START = "<!-- feed:start -->"
END = "<!-- feed:end -->"


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read()


def fmt_date(dt):
    return f"{dt.strftime('%b')} {dt.day}, {dt.year}"


def md_escape(text):
    return (
        text.replace("\\", "\\\\")
        .replace("[", "\\[")
        .replace("]", "\\]")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def clean_link(url):
    # Drop tracking query strings (Medium appends ?source=rss-...).
    parts = urlsplit(url)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))


def youtube_items():
    root = ET.fromstring(fetch(YT_FEED))
    items = []
    for entry in root.findall(f"{ATOM}entry")[:3]:
        title = entry.findtext(f"{ATOM}title")
        link_el = entry.find(f"{ATOM}link")
        published = entry.findtext(f"{ATOM}published")
        if not (title and link_el is not None and published):
            continue
        link = link_el.get("href")
        if not link:
            continue
        year, month, day = (
            int(published[0:4]),
            int(published[5:7]),
            int(published[8:10]),
        )
        from datetime import date

        items.append((title.strip(), link.strip(), fmt_date(date(year, month, day))))
    return items


def medium_items():
    root = ET.fromstring(fetch(MEDIUM_FEED))
    items = []
    for item in root.findall("./channel/item")[:3]:
        title = item.findtext("title")
        link = item.findtext("link")
        pub = item.findtext("pubDate")
        if not (title and link and pub):
            continue
        dt = parsedate_to_datetime(pub)
        items.append((title.strip(), clean_link(link.strip()), fmt_date(dt)))
    return items


def render_section(videos, posts):
    lines = ["", "**YouTube, Dead End**"]
    for title, link, date in videos:
        lines.append(f"- [{md_escape(title)}]({link}) ({date})")
    lines.append("")
    lines.append("**Medium**")
    for title, link, date in posts:
        lines.append(f"- [{md_escape(title)}]({link}) ({date})")
    lines.append("")
    lines.append(
        "<sub>auto-updated daily from the Dead End YouTube and Medium feeds</sub>"
    )
    lines.append("")
    return "\n".join(lines)


def main():
    try:
        videos = youtube_items()
        posts = medium_items()
    except (urllib.error.URLError, ET.ParseError, ValueError) as exc:
        print(f"warning: feed fetch failed ({exc}); keeping previous section")
        return 0

    if not videos or not posts:
        print(
            "warning: a feed came back empty "
            f"(youtube={len(videos)} medium={len(posts)}); "
            "keeping previous section"
        )
        return 0

    if not README.exists():
        print("warning: README.md not found; nothing to update")
        return 0

    text = README.read_text(encoding="utf-8")
    pattern = re.compile(
        re.escape(START) + r"(.*?)" + re.escape(END), re.DOTALL
    )
    match = pattern.search(text)
    if not match:
        print("warning: no feed markers in README.md; nothing to update")
        return 0

    new_section = render_section(videos, posts)
    if match.group(1) == new_section:
        print("feed section already up to date")
        return 0

    updated = text[: match.start(1)] + new_section + text[match.end(1):]
    README.write_text(updated, encoding="utf-8")
    print(
        f"updated README feed section "
        f"({len(videos)} videos, {len(posts)} posts)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
