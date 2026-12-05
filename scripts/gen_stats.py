#!/usr/bin/env python3
"""Generate assets/stats.svg + assets/stats-light.svg for Jineshgoud.

Stdlib only, no pip dependencies. Uses the public GitHub REST API
(public repos, followers, total stars) and the GraphQL API for the
contribution count in the last year (needs GITHUB_TOKEN).

Both a dark and a light variant are rendered so the README can switch
with the viewer's GitHub theme via <picture>.

On any API failure the previous SVGs are kept and the script exits 0,
so the workflow never breaks. If no previous SVGs exist, placeholders
with dashes are written so the README never shows a broken image.
"""

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

USER = "Jineshgoud"
ROOT = Path(__file__).resolve().parent.parent
OUT_DARK = ROOT / "assets" / "stats.svg"
OUT_LIGHT = ROOT / "assets" / "stats-light.svg"

API = "https://api.github.com"
UA = {"User-Agent": "jineshgoud-profile-stats (python-stdlib)"}

MONO = (
    "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "
    "'Liberation Mono', 'Courier New', monospace"
)

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "box": "#161b22",
        "border": "#30363d",
        "divider": "#21262d",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "accent": "#00ff88",
    },
    "light": {
        "bg": "#ffffff",
        "box": "#f6f8fa",
        "border": "#d0d7de",
        "divider": "#d8dee4",
        "text": "#1f2328",
        "muted": "#656d76",
        "accent": "#1a7f37",
    },
}

BOX_TEMPLATE = """    <g>
      <rect x="{x}" y="64" width="179" height="112" rx="8" fill="{box}" stroke="{border}"/>
      <text x="{cx}" y="100" text-anchor="middle" font-family="{mono}" font-size="11" letter-spacing="1.5" fill="{muted}">{label}</text>
      <text x="{cx}" y="142" text-anchor="middle" font-family="{mono}" font-size="30" font-weight="bold" fill="{accent}">{value}</text>
    </g>
"""

SVG_TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" width="800" height="200" viewBox="0 0 800 200" role="img" aria-label="github stats for Jineshgoud">
  <rect x="8" y="8" width="784" height="184" rx="12" fill="{bg}" stroke="{border}"/>
  <circle cx="32" cy="30" r="6" fill="#ff5f56"/>
  <circle cx="56" cy="30" r="6" fill="#ffbd2e"/>
  <circle cx="80" cy="30" r="6" fill="#27c93f"/>
  <text x="110" y="34" font-family="{mono}" font-size="13" fill="{muted}">jinesh@aria: ~/stats</text>
  <line x1="24" y1="48" x2="776" y2="48" stroke="{divider}" stroke-width="1"/>
{boxes}</svg>
"""


def fmt(n):
    return f"{n:,}" if isinstance(n, int) else "--"


def render(repos, stars, followers, contribs, theme):
    t = THEMES[theme]
    stats = [
        ("PUBLIC REPOS", fmt(repos)),
        ("TOTAL STARS", fmt(stars)),
        ("FOLLOWERS", fmt(followers)),
        ("CONTRIBUTIONS / 1Y", fmt(contribs)),
    ]
    boxes = []
    for i, (label, value) in enumerate(stats):
        x = 24 + i * 191
        boxes.append(
            BOX_TEMPLATE.format(x=x, cx=x + 89, label=label, value=value, **t, mono=MONO)
        )
    return SVG_TEMPLATE.format(boxes="".join(boxes), mono=MONO, **t)


def _get_json(url, token=None):
    headers = dict(UA)
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def _post_json(url, payload, token):
    headers = dict(UA)
    headers["Authorization"] = f"Bearer {token}"
    headers["Content-Type"] = "application/json"
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(), headers=headers
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def fetch_stats(token):
    user = _get_json(f"{API}/users/{USER}", token)
    repos = user.get("public_repos")
    followers = user.get("followers")

    stars = 0
    page = 1
    while True:
        batch = _get_json(
            f"{API}/users/{USER}/repos?per_page=100&page={page}", token
        )
        if not batch:
            break
        stars += sum(r.get("stargazers_count", 0) for r in batch)
        if len(batch) < 100:
            break
        page += 1

    contribs = None
    if token:
        query = {
            "query": (
                "query($login:String!){user(login:$login){"
                "contributionsCollection{contributionCalendar{"
                "totalContributions}}}}"
            ),
            "variables": {"login": USER},
        }
        data = _post_json(f"{API}/graphql", query, token)
        contribs = data["data"]["user"]["contributionsCollection"][
            "contributionCalendar"
        ]["totalContributions"]
    return repos, stars, followers, contribs


def write_both(repos, stars, followers, contribs):
    OUT_DARK.parent.mkdir(parents=True, exist_ok=True)
    OUT_DARK.write_text(
        render(repos, stars, followers, contribs, "dark"), encoding="utf-8"
    )
    OUT_LIGHT.write_text(
        render(repos, stars, followers, contribs, "light"), encoding="utf-8"
    )


def main():
    token = os.environ.get("GITHUB_TOKEN") or None
    try:
        repos, stars, followers, contribs = fetch_stats(token)
    except (urllib.error.URLError, KeyError, TypeError, ValueError) as exc:
        print(
            f"warning: GitHub API failed ({exc}); keeping previous stats SVGs",
            file=sys.stderr,
        )
        if OUT_DARK.exists() and OUT_LIGHT.exists():
            return 0
        write_both(None, None, None, None)
        print("wrote placeholder stats SVGs")
        return 0

    write_both(repos, stars, followers, contribs)
    print(
        f"wrote stats.svg + stats-light.svg "
        f"(repos={repos} stars={stars} followers={followers} "
        f"contribs={contribs})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
