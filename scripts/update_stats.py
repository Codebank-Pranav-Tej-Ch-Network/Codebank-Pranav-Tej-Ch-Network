"""Generate minimalist dark and light GitHub activity SVGs using stdlib only."""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from xml.sax.saxutils import escape

GRAPHQL_ENDPOINT = "https://api.github.com/graphql"
DEFAULT_USER = "Codebank-Pranav-Tej-Ch-Network"

STATS_QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
      }
    }
    pullRequests {
      totalCount
    }
    repositories(
      first: 100
      after: $cursor
      ownerAffiliations: OWNER
      isFork: false
    ) {
      totalCount
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
  }
}
"""

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "border": "#21262D",
        "divider": "#21262D",
        "title": "#E6EDF3",
        "muted": "#8B949E",
        "value": "#F0F6FC",
        "accent": "#C084FC",
        "accent_dot": "#A855F7",
        "bar_bg": "#161B22",
    },
    "light": {
        "bg": "#FFFFFF",
        "border": "#D0D7DE",
        "divider": "#E5E7EB",
        "title": "#1F2328",
        "muted": "#57606A",
        "value": "#111827",
        "accent": "#7C3AED",
        "accent_dot": "#9333EA",
        "bar_bg": "#F3F4F6",
    },
}

FALLBACK_LANG_COLORS = [
    "#A855F7",
    "#6366F1",
    "#38BDF8",
    "#10B981",
    "#F59E0B",
]


def graphql_request(token, query, variables):
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_ENDPOINT,
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "profile-activity-svg-generator",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub GraphQL HTTP {exc.code}: {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"GitHub GraphQL request failed: {exc}") from exc

    if data.get("errors"):
        raise RuntimeError(f"GitHub GraphQL errors: {json.dumps(data['errors'])}")
    if not data.get("data") or not data["data"].get("user"):
        raise RuntimeError("GitHub GraphQL response missing user data.")
    return data["data"]["user"]


def fetch_github_stats(username, token):
    contributions = 0
    commits = 0
    prs = 0
    repo_count = 0
    lang_totals = {}
    lang_colors = {}

    cursor = None
    first_page = True

    while True:
        user = graphql_request(
            token,
            STATS_QUERY,
            {"login": username, "cursor": cursor},
        )
        if first_page:
            contrib = user["contributionsCollection"]
            commits = (
                contrib.get("totalCommitContributions", 0)
                + contrib.get("restrictedContributionsCount", 0)
            )
            contributions = (
                (contrib.get("contributionCalendar") or {}).get("totalContributions", commits)
            )
            prs = user["pullRequests"]["totalCount"]
            repo_count = user["repositories"]["totalCount"]
            first_page = False

        repos = user["repositories"]
        for node in repos.get("nodes") or []:
            if not node:
                continue
            edges = (node.get("languages") or {}).get("edges") or []
            for edge in edges:
                size = edge.get("size", 0)
                lang_node = edge.get("node") or {}
                name = lang_node.get("name")
                color = lang_node.get("color")
                if not name or size <= 0:
                    continue
                lang_totals[name] = lang_totals.get(name, 0) + size
                if color and name not in lang_colors:
                    lang_colors[name] = color

        page_info = repos.get("pageInfo") or {}
        if not page_info.get("hasNextPage"):
            break
        cursor = page_info.get("endCursor")
        if not cursor:
            break

    top_raw = sorted(lang_totals.items(), key=lambda kv: kv[1], reverse=True)[:5]
    total_top_bytes = sum(size for _, size in top_raw)
    top_languages = []
    for idx, (name, size) in enumerate(top_raw):
        pct = (size / total_top_bytes * 100.0) if total_top_bytes > 0 else 0.0
        color = lang_colors.get(name) or FALLBACK_LANG_COLORS[idx % len(FALLBACK_LANG_COLORS)]
        top_languages.append({"name": name, "pct": pct, "color": color})

    return {
        "username": username,
        "contributions": contributions,
        "commits": commits,
        "prs": prs,
        "repos": repo_count,
        "top_languages": top_languages,
    }


def sample_stats_for_dry_run(username):
    """Local-only sample payload used exclusively with --dry-run to verify SVG XML."""
    return {
        "username": username,
        "contributions": 1412,
        "commits": 1248,
        "prs": 34,
        "repos": 28,
        "top_languages": [
            {"name": "Python", "pct": 52.4, "color": "#3572A5"},
            {"name": "C++", "pct": 18.6, "color": "#F34B7D"},
            {"name": "C", "pct": 14.2, "color": "#555555"},
            {"name": "TypeScript", "pct": 9.3, "color": "#3178C6"},
            {"name": "Shell", "pct": 5.5, "color": "#89E051"},
        ],
    }


def safe_hex_color(color, fallback="#A855F7"):
    if isinstance(color, str) and len(color) in (4, 7) and color.startswith("#"):
        hex_part = color[1:]
        if all(ch in "0123456789abcdefABCDEF" for ch in hex_part):
            return color
    return fallback


def render_svg(stats, theme_name):
    theme = THEMES[theme_name]
    username = escape(str(stats["username"]))

    metrics = [
        ("Contributions (1Y)", f"{int(stats['contributions']):,}", 28, 78),
        ("Commits (1Y)", f"{int(stats['commits']):,}", 192, 78),
        ("Pull Requests", f"{int(stats['prs']):,}", 28, 134),
        ("Repositories", f"{int(stats['repos']):,}", 192, 134),
    ]

    metrics_svg = []
    for label, value, x, y in metrics:
        metrics_svg.append(
            f'  <text x="{x}" y="{y}" font-size="11" font-weight="500" '
            f'fill="{theme["muted"]}" letter-spacing="0.2">{escape(label)}</text>'
        )
        metrics_svg.append(
            f'  <text x="{x}" y="{y + 27}" font-size="24" font-weight="700" '
            f'fill="{theme["value"]}">{escape(value)}</text>'
        )

    bar_x = 384
    bar_y = 74
    bar_w = 308
    bar_h = 8

    top_langs = stats.get("top_languages") or []
    bar_segments = []
    legend_svg = []

    if top_langs:
        total_pct = sum(max(0.0, float(item["pct"])) for item in top_langs) or 100.0
        cur_x = float(bar_x)
        for idx, item in enumerate(top_langs):
            pct = max(0.0, float(item["pct"]))
            seg_w = (pct / total_pct) * bar_w
            if idx == len(top_langs) - 1:
                seg_w = max(0.0, (bar_x + bar_w) - cur_x)
            color = safe_hex_color(item.get("color"), FALLBACK_LANG_COLORS[idx % len(FALLBACK_LANG_COLORS)])
            bar_segments.append(
                f'    <rect x="{cur_x:.2f}" y="{bar_y}" width="{seg_w:.2f}" height="{bar_h}" fill="{color}" />'
            )
            cur_x += seg_w

        col_positions = [384, 544]
        row_start_y = 104
        row_step_y = 22
        for idx, item in enumerate(top_langs[:5]):
            col = idx % 2
            row = idx // 2
            lx = col_positions[col]
            ly = row_start_y + row * row_step_y
            color = safe_hex_color(item.get("color"), FALLBACK_LANG_COLORS[idx % len(FALLBACK_LANG_COLORS)])
            name = escape(str(item["name"]))
            pct_str = f"{float(item['pct']):.1f}%"
            pct_x = lx + 148 if col == 0 else bar_x + bar_w
            legend_svg.append(
                f'  <circle cx="{lx + 4}" cy="{ly - 3.5}" r="3.5" fill="{color}" />'
            )
            legend_svg.append(
                f'  <text x="{lx + 14}" y="{ly}" font-size="11.5" fill="{theme["title"]}">{name}</text>'
            )
            legend_svg.append(
                f'  <text x="{pct_x}" y="{ly}" text-anchor="end" font-size="11" '
                f'fill="{theme["muted"]}">{pct_str}</text>'
            )
    else:
        legend_svg.append(
            f'  <text x="{bar_x}" y="110" font-size="11.5" fill="{theme["muted"]}">'
            f'No language data available</text>'
        )

    clip_id = f"lang-bar-clip-{theme_name}"
    font_family = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" width="720" height="196" '
        'viewBox="0 0 720 196" role="img" '
        f'aria-label="GitHub activity summary for {username}">',
        "  <defs>",
        f'    <clipPath id="{clip_id}">',
        f'      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4" />',
        "    </clipPath>",
        "  </defs>",
        f'  <g font-family="{font_family}">',
        f'  <rect x="0.5" y="0.5" width="719" height="195" rx="10" '
        f'fill="{theme["bg"]}" stroke="{theme["border"]}" />',
        f'  <circle cx="32" cy="28" r="4" fill="{theme["accent_dot"]}" />',
        f'  <text x="44" y="32" font-size="11.5" font-weight="700" '
        f'fill="{theme["title"]}" letter-spacing="1.2">GITHUB ACTIVITY</text>',
        f'  <text x="692" y="32" text-anchor="end" font-size="11.5" font-weight="500" '
        f'fill="{theme["accent"]}">@{username}</text>',
        f'  <line x1="28" y1="48" x2="692" y2="48" stroke="{theme["divider"]}" stroke-width="1" />',
        *metrics_svg,
        f'  <line x1="358" y1="66" x2="358" y2="168" stroke="{theme["divider"]}" stroke-width="1" />',
        f'  <text x="{bar_x}" y="66" font-size="10.5" font-weight="600" '
        f'fill="{theme["muted"]}" letter-spacing="0.9">TOP LANGUAGES</text>',
        f'  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4" '
        f'fill="{theme["bar_bg"]}" />',
        f'  <g clip-path="url(#{clip_id})">',
        *bar_segments,
        "  </g>",
        *legend_svg,
        "  </g>",
        "</svg>",
        "",
    ]
    return "\n".join(lines)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate dark and light GitHub activity SVGs."
    )
    parser.add_argument(
        "--output-dir",
        default="assets",
        help="Directory where stats-dark.svg and stats-light.svg are written.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Render sample SVGs locally without calling the GitHub API.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    username = os.environ.get("GITHUB_ACTOR") or DEFAULT_USER

    if args.dry_run:
        stats = sample_stats_for_dry_run(username)
    else:
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            print("Error: GITHUB_TOKEN environment variable is required.", file=sys.stderr)
            return 1
        stats = fetch_github_stats(username, token)

    os.makedirs(args.output_dir, exist_ok=True)
    for theme_name in ("dark", "light"):
        out_path = os.path.join(args.output_dir, f"stats-{theme_name}.svg")
        svg_content = render_svg(stats, theme_name)
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(svg_content)
        print(f"Wrote {out_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
