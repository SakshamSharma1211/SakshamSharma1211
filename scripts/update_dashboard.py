"""
Fetch live GitHub GraphQL stats for SakshamSharma1211 and render self-updating
animated SVGs (stats-card.svg, languages-card.svg, activity-wave.svg).
Runs locally via `gh` CLI or in GitHub Actions via `GITHUB_TOKEN`.
"""

import datetime
import json
import os
import subprocess
import urllib.request

USERNAME = os.environ.get("GITHUB_USERNAME", "SakshamSharma1211")
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
os.makedirs(ASSETS, exist_ok=True)

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(first: 40, ownerAffiliations: OWNER) {
      totalCount
      nodes {
        name
        stargazerCount
        forkCount
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name color }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            date
          }
        }
      }
    }
  }
}
"""


def fetch_graphql():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        payload = json.dumps({"query": QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "Saksham-Profile-Updater",
            },
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))["data"]["user"]

    # Local fallback using authenticated gh CLI
    out = subprocess.check_output(
        ["gh", "api", "graphql", "-F", f"login={USERNAME}", "-f", f"query={QUERY}"],
        text=True,
        encoding="utf-8",
    )
    return json.loads(out)["data"]["user"]


def compute_streaks(days):
    longest = 0
    cur = 0
    for d in days:
        if d["contributionCount"] > 0:
            cur += 1
            longest = max(longest, cur)
        else:
            cur = 0

    # Active current streak counting back from latest non-zero day within today/yesterday
    active = 0
    non_empty = [d for d in days]
    idx = len(non_empty) - 1
    while idx >= 0 and non_empty[idx]["contributionCount"] == 0 and idx >= len(non_empty) - 2:
        idx -= 1
    while idx >= 0 and non_empty[idx]["contributionCount"] > 0:
        active += 1
        idx -= 1
    return active, longest


def render_stats_card(data, active_streak, best_streak):
    cc = data["contributionsCollection"]
    total_contribs = cc["contributionCalendar"]["totalContributions"]
    commits = cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
    prs = cc["totalPullRequestContributions"]
    issues = cc["totalIssueContributions"]
    repos = data["repositories"]["totalCount"]
    stars = sum(r["stargazerCount"] for r in data["repositories"]["nodes"])

    # Circumference for r=46 is ~289
    ring_fill = min(275, max(45, int((total_contribs / max(200, total_contribs + 20)) * 289)))

    svg = f"""
<svg width="435" height="215" viewBox="0 0 435 215" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="stBg" x1="0" y1="0" x2="435" y2="215" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#060812"/>
      <stop offset="100%" stop-color="#0e091b"/>
    </linearGradient>
    <linearGradient id="ringG" x1="0" y1="0" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00f0ff"/>
      <stop offset="100%" stop-color="#a855f7"/>
    </linearGradient>
    <style>
      .h {{ font-family: system-ui, -apple-system, sans-serif; font-weight: 700; font-size: 16px; }}
      .lbl {{ font-family: system-ui, -apple-system, sans-serif; font-size: 12.5px; fill: #94a3b8; }}
      .val {{ font-family: ui-monospace, Consolas, monospace; font-size: 13px; font-weight: 700; fill: #f8fafc; }}
      .big {{ font-family: system-ui, -apple-system, sans-serif; font-weight: 800; font-size: 24px; fill: #ffffff; }}
      .sub {{ font-family: ui-monospace, Consolas, monospace; font-size: 9.5px; fill: #00f0ff; }}
    </style>
  </defs>

  <rect x="1" y="1" width="433" height="213" rx="16" fill="url(#stBg)" stroke="#00f0ff" stroke-opacity="0.35" stroke-width="1.2"/>
  <text x="22" y="30" fill="#ffffff" class="h">GitHub Telemetry</text>
  <text x="413" y="30" text-anchor="end" class="sub">AUTO-SYNCED</text>

  <!-- Animated circular gauge -->
  <g transform="translate(82, 118)">
    <circle r="46" stroke="#1e293b" stroke-width="8" fill="none"/>
    <circle r="46" stroke="url(#ringG)" stroke-width="8" stroke-linecap="round" fill="none"
      transform="rotate(-90)" stroke-dasharray="{ring_fill} 289">
      <animate attributeName="stroke-dasharray" values="0 289;{ring_fill} 289" dur="1.6s" fill="freeze"/>
    </circle>
    <text x="0" y="3" text-anchor="middle" class="big">{total_contribs}</text>
    <text x="0" y="21" text-anchor="middle" class="sub">YEAR CONTS</text>
  </g>

  <!-- Stats rows -->
  <g transform="translate(168, 66)">
    <text x="0" y="0" class="lbl">Total Commits</text>
    <text x="242" y="0" text-anchor="end" class="val">{commits}</text>
    <rect x="0" y="8" width="242" height="4" rx="2" fill="#1e293b"/>
    <rect x="0" y="8" width="195" height="4" rx="2" fill="#00f0ff">
      <animate attributeName="width" values="0;195" dur="1.2s" fill="freeze"/>
    </rect>

    <text x="0" y="34" class="lbl">Best Commit Streak</text>
    <text x="242" y="34" text-anchor="end" class="val">{best_streak} days</text>
    <rect x="0" y="42" width="242" height="4" rx="2" fill="#1e293b"/>
    <rect x="0" y="42" width="{min(242, max(40, best_streak * 14))}" height="4" rx="2" fill="#a855f7">
      <animate attributeName="width" values="0;{min(242, max(40, best_streak * 14))}" dur="1.4s" fill="freeze"/>
    </rect>

    <text x="0" y="68" class="lbl">Repositories (Owned)</text>
    <text x="242" y="68" text-anchor="end" class="val">{repos}</text>
    <rect x="0" y="76" width="242" height="4" rx="2" fill="#1e293b"/>
    <rect x="0" y="76" width="{min(242, max(50, repos * 16))}" height="4" rx="2" fill="#34d399">
      <animate attributeName="width" values="0;{min(242, max(50, repos * 16))}" dur="1.6s" fill="freeze"/>
    </rect>

    <text x="0" y="102" class="lbl">PRs / Issues / Stars</text>
    <text x="242" y="102" text-anchor="end" class="val">{prs} · {issues} · {stars}</text>
    <rect x="0" y="110" width="242" height="4" rx="2" fill="#1e293b"/>
    <rect x="0" y="110" width="96" height="4" rx="2" fill="#ec4899">
      <animate attributeName="width" values="0;96" dur="1.8s" fill="freeze"/>
    </rect>
  </g>
</svg>
"""
    with open(os.path.join(ASSETS, "stats-card.svg"), "w", encoding="utf-8") as f:
        f.write(svg.strip() + "\n")
    print("Updated stats-card.svg")


def render_languages_card(data):
    totals = {}
    palette = {
        "Python": "#00f0ff",
        "JavaScript": "#fbbf24",
        "TypeScript": "#38bdf8",
        "HTML": "#fb7185",
        "CSS": "#a855f7",
        "Jupyter Notebook": "#34d399",
    }
    for repo in data["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in ("PLpgSQL", "Dockerfile"):
                continue
            totals[name] = totals.get(name, 0) + edge["size"]

    grand = max(1, sum(totals.values()))
    top = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)[:5]

    # Stacked bar segments across width 390
    bar_parts = []
    cur_x = 22.0
    total_w = 391.0
    for name, sz in top:
        seg_w = (sz / grand) * total_w
        col = palette.get(name, "#94a3b8")
        bar_parts.append(f'<rect x="{cur_x:.1f}" y="48" width="{seg_w:.1f}" height="9" rx="2" fill="{col}"/>')
        cur_x += seg_w

    rows = []
    for i, (name, sz) in enumerate(top):
        pct = (sz / grand) * 100.0
        col = palette.get(name, "#94a3b8")
        y = 84 + i * 24
        bw = min(185.0, max(12.0, (pct / 100.0) * 185.0))
        rows.append(
            f'<circle cx="28" cy="{y - 4}" r="4.5" fill="{col}"/>'
            f'<text x="42" y="{y}" class="lbl">{name}</text>'
            f'<rect x="172" y="{y - 8}" width="185" height="6" rx="3" fill="#1e293b"/>'
            f'<rect x="172" y="{y - 8}" width="{bw:.1f}" height="6" rx="3" fill="{col}">'
            f'<animate attributeName="width" values="0;{bw:.1f}" dur="{1.0 + i * 0.2:.1f}s" fill="freeze"/></rect>'
            f'<text x="413" y="{y}" text-anchor="end" class="val">{pct:.1f}%</text>'
        )

    svg = f"""
<svg width="435" height="215" viewBox="0 0 435 215" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="lgBg" x1="0" y1="0" x2="435" y2="215" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#060812"/>
      <stop offset="100%" stop-color="#0e091b"/>
    </linearGradient>
    <style>
      .h {{ font-family: system-ui, -apple-system, sans-serif; font-weight: 700; font-size: 16px; }}
      .lbl {{ font-family: system-ui, -apple-system, sans-serif; font-size: 12.5px; fill: #cbd5e1; }}
      .val {{ font-family: ui-monospace, Consolas, monospace; font-size: 12px; font-weight: 700; fill: #f8fafc; }}
      .sub {{ font-family: ui-monospace, Consolas, monospace; font-size: 9.5px; fill: #a855f7; }}
    </style>
  </defs>

  <rect x="1" y="1" width="433" height="213" rx="16" fill="url(#lgBg)" stroke="#a855f7" stroke-opacity="0.35" stroke-width="1.2"/>
  <text x="22" y="30" fill="#ffffff" class="h">Top Languages</text>
  <text x="413" y="30" text-anchor="end" class="sub">REAL REPO BYTES</text>

  {''.join(bar_parts)}
  {''.join(rows)}
</svg>
"""
    with open(os.path.join(ASSETS, "languages-card.svg"), "w", encoding="utf-8") as f:
        f.write(svg.strip() + "\n")
    print("Updated languages-card.svg")


def render_activity_wave(weeks):
    weekly_totals = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks[-26:]]
    peak = max(1, max(weekly_totals))
    w, h = 900, 150
    left, right, top, bottom = 36, 864, 44, 122
    step_x = (right - left) / max(1, len(weekly_totals) - 1)

    pts = []
    for i, val in enumerate(weekly_totals):
        x = left + i * step_x
        y = bottom - (val / peak) * (bottom - top)
        pts.append((x, y, val))

    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pts)
    area = f"M {left},{bottom} " + " ".join(f"L {x:.1f},{y:.1f}" for x, y, _ in pts) + f" L {right},{bottom} Z"
    line = f"M {pts[0][0]:.1f},{pts[0][1]:.1f} " + " ".join(f"L {x:.1f},{y:.1f}" for x, y, _ in pts[1:])

    dots = []
    for x, y, val in pts:
        if val > 0:
            dots.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="#00f0ff">'
                f'<animate attributeName="r" values="3;5;3" dur="2.6s" repeatCount="indefinite"/></circle>'
            )

    svg = f"""
<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="waveArea" x1="0" y1="40" x2="0" y2="125" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#a855f7" stop-opacity="0.02"/>
    </linearGradient>
    <linearGradient id="waveStroke" x1="0" y1="0" x2="900" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f0ff"/>
      <stop offset="60%" stop-color="#a855f7"/>
      <stop offset="100%" stop-color="#ec4899"/>
    </linearGradient>
    <style>
      .h {{ font-family: system-ui, -apple-system, sans-serif; font-weight: 700; font-size: 14px; fill: #ffffff; }}
      .m {{ font-family: ui-monospace, Consolas, monospace; font-size: 10px; fill: #94a3b8; }}
    </style>
  </defs>

  <rect x="1" y="1" width="898" height="148" rx="16" fill="#060812" stroke="#00f0ff" stroke-opacity="0.28" stroke-width="1.2"/>
  <text x="24" y="26" class="h">26-Week Contribution Pulse</text>
  <text x="876" y="26" text-anchor="end" class="m">Peak: {peak} commits / week</text>

  <path d="{area}" fill="url(#waveArea)"/>
  <path d="{line}" stroke="url(#waveStroke)" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
  {''.join(dots)}
</svg>
"""
    with open(os.path.join(ASSETS, "activity-wave.svg"), "w", encoding="utf-8") as f:
        f.write(svg.strip() + "\n")
    print("Updated activity-wave.svg")


def main():
    data = fetch_graphql()
    weeks = data["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    active_streak, best_streak = compute_streaks(days)
    render_stats_card(data, active_streak, best_streak)
    render_languages_card(data)
    render_activity_wave(weeks)


if __name__ == "__main__":
    main()
