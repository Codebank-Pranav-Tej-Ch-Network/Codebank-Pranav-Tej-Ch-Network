import json
import math
import os
import urllib.request
from datetime import datetime, timezone

USERNAME = os.environ["GITHUB_ACTOR"]
TOKEN = os.environ["GITHUB_TOKEN"]
OUTPUT_PATH = "assets/zafkiel-commits.svg"

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            weekday
          }
        }
      }
    }
  }
}
"""


def fetch_calendar():
    payload = json.dumps({"query": QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "zafkiel-commit-engine",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def compute_stats(weeks):
    days = [d for w in weeks for d in w["contributionDays"]]
    max_day = max((d["contributionCount"] for d in days), default=0)

    cur_streak = 0
    for idx, d in enumerate(reversed(days)):
        if d["contributionCount"] > 0:
            cur_streak += 1
        elif idx == 0:
            continue
        else:
            break

    longest = 0
    run = 0
    for d in days:
        if d["contributionCount"] > 0:
            run += 1
            longest = max(longest, run)
        else:
            run = 0

    return cur_streak, longest, max_day


def cell_color(count):
    if count == 0:
        return "#161421"
    if count <= 2:
        return "#581c35"
    if count <= 5:
        return "#9f1239"
    if count <= 9:
        return "#e11d48"
    return "#fbbf24"


def build_svg(cal):
    weeks = cal["weeks"][-52:]
    total = cal["totalContributions"]
    cur_streak, longest, max_day = compute_stats(weeks)
    peak_threshold = max(4, max_day // 2) if max_day else 4

    cx, cy = 112, 118
    numerals = ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
    numeral_svg = []
    for i, num in enumerate(numerals):
        ang = math.radians(i * 30 - 90)
        nx = cx + 67 * math.cos(ang)
        ny = cy + 67 * math.sin(ang) + 3.5
        numeral_svg.append(
            f'<text x="{nx:.1f}" y="{ny:.1f}" text-anchor="middle" '
            f'fill="#FDE68A" font-size="9" font-family="Georgia, serif" '
            f'font-weight="bold" opacity="0.9">{num}</text>'
        )

    gx, gy = 232, 68
    cell, gap = 10.2, 2.4
    step = cell + gap
    cells_svg = []

    for w_idx, week in enumerate(weeks):
        for day in week["contributionDays"]:
            wd = day["weekday"]
            cnt = day["contributionCount"]
            x = gx + w_idx * step
            y = gy + wd * step
            fill = cell_color(cnt)

            if cnt >= peak_threshold:
                delay = (w_idx * 0.11) % 5.5
                cells_svg.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" '
                    f'rx="2.2" fill="{fill}" class="peak-cell" '
                    f'style="animation-delay:{delay:.2f}s"/>'
                )
            else:
                cells_svg.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" '
                    f'rx="2.2" fill="{fill}"/>'
                )

    lane_y = [gy + r * step + cell / 2 for r in (1, 3, 5)]
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 232" width="920" height="232">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#090810"/>
      <stop offset="55%" stop-color="#120c1c"/>
      <stop offset="100%" stop-color="#1b0d18"/>
    </linearGradient>
    <radialGradient id="clockHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#F59E0B" stop-opacity="0.32"/>
      <stop offset="60%" stop-color="#E11D48" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#090810" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="bulletRed" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#E11D48" stop-opacity="0"/>
      <stop offset="70%" stop-color="#F43F5E" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#FEF08A" stop-opacity="1"/>
    </linearGradient>
    <linearGradient id="bulletGold" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#D97706" stop-opacity="0"/>
      <stop offset="75%" stop-color="#FBBF24" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="1"/>
    </linearGradient>
    <clipPath id="clipCard">
      <rect width="920" height="232" rx="12" ry="12"/>
    </clipPath>
    <clipPath id="clipMatrix">
      <rect x="224" y="56" width="674" height="114"/>
    </clipPath>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
      .spin-cw {{ transform-origin: {cx}px {cy}px; animation: spin 42s linear infinite; }}
      .spin-ccw {{ transform-origin: {cx}px {cy}px; animation: spin 24s linear reverse infinite; }}
      .hand-fast {{ transform-origin: {cx}px {cy}px; animation: spin 10s linear infinite; }}
      .hand-slow {{ transform-origin: {cx}px {cy}px; animation: spin 60s linear infinite; }}
      @keyframes spin {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}

      .eye-pulse {{ animation: eyeGlow 2.8s ease-in-out infinite; }}
      @keyframes eyeGlow {{ 0%, 100% {{ opacity: 0.72; }} 50% {{ opacity: 1; }} }}

      .peak-cell {{ animation: flare 2.8s ease-in-out infinite; }}
      @keyframes flare {{
        0%, 100% {{ opacity: 0.85; }}
        50% {{ opacity: 1; filter: drop-shadow(0 0 4px #FBBF24); }}
      }}

      .bullet-1 {{ animation: fireA 4.6s cubic-bezier(0.2, 0.7, 0.3, 1) infinite; }}
      .bullet-2 {{ animation: fireB 5.8s cubic-bezier(0.2, 0.7, 0.3, 1) 1.7s infinite; }}
      .bullet-3 {{ animation: fireA 5.2s cubic-bezier(0.2, 0.7, 0.3, 1) 3.1s infinite; }}
      @keyframes fireA {{
        0%   {{ transform: translateX(-80px); opacity: 0; }}
        8%   {{ opacity: 1; }}
        72%  {{ transform: translateX(700px); opacity: 0.95; }}
        82%  {{ transform: translateX(730px); opacity: 0; }}
        100% {{ transform: translateX(730px); opacity: 0; }}
      }}
      @keyframes fireB {{
        0%   {{ transform: translateX(720px); opacity: 0; }}
        10%  {{ opacity: 0.95; }}
        74%  {{ transform: translateX(-80px); opacity: 0.9; }}
        85%  {{ transform: translateX(-100px); opacity: 0; }}
        100% {{ transform: translateX(-100px); opacity: 0; }}
      }}

      .petal-1 {{ animation: drift 9s linear infinite; }}
      .petal-2 {{ animation: drift 12s linear 3s infinite; }}
      @keyframes drift {{
        0%   {{ transform: translate(0px, -15px) rotate(0deg); opacity: 0; }}
        15%  {{ opacity: 0.75; }}
        85%  {{ opacity: 0.55; }}
        100% {{ transform: translate(-70px, 240px) rotate(220deg); opacity: 0; }}
      }}
    </style>
  </defs>

  <g clip-path="url(#clipCard)">
    <rect width="920" height="232" fill="url(#bgGrad)"/>

    <g fill="#E11D48" opacity="0.55">
      <ellipse cx="410" cy="0" rx="5" ry="2.5" class="petal-1"/>
      <ellipse cx="760" cy="0" rx="4.5" ry="2.2" class="petal-2"/>
    </g>

    <circle cx="{cx}" cy="{cy}" r="96" fill="url(#clockHalo)"/>

    <g class="spin-cw">
      <circle cx="{cx}" cy="{cy}" r="82" fill="none" stroke="#D97706" stroke-width="1.4" stroke-opacity="0.65"/>
      <circle cx="{cx}" cy="{cy}" r="76" fill="none" stroke="#FBBF24" stroke-width="0.8" stroke-dasharray="3 4" stroke-opacity="0.6"/>
      <circle cx="{cx}" cy="{cy}" r="55" fill="none" stroke="#B45309" stroke-width="1.2" stroke-opacity="0.7"/>
      {"".join(numeral_svg)}
    </g>

    <g class="spin-ccw">
      <circle cx="{cx}" cy="{cy}" r="42" fill="none" stroke="#E11D48" stroke-width="1.6" stroke-dasharray="6 4" stroke-opacity="0.75"/>
      <circle cx="{cx}" cy="{cy}" r="31" fill="none" stroke="#FBBF24" stroke-width="1" stroke-dasharray="2 6" stroke-opacity="0.75"/>
    </g>

    <circle cx="{cx}" cy="{cy}" r="20" fill="#1C0A13" stroke="#F59E0B" stroke-width="1.6" class="eye-pulse"/>
    <circle cx="{cx}" cy="{cy}" r="12" fill="#E11D48" opacity="0.85" class="eye-pulse"/>
    <circle cx="{cx}" cy="{cy}" r="4.5" fill="#FEF08A"/>

    <g class="hand-slow" stroke="#FDE68A" stroke-linecap="round">
      <line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 44}" stroke-width="2.2"/>
    </g>
    <g class="hand-fast" stroke="#F43F5E" stroke-linecap="round">
      <line x1="{cx}" y1="{cy}" x2="{cx + 56}" y2="{cy}" stroke-width="1.5"/>
    </g>

    <text x="232" y="34" class="mono" font-size="12" font-weight="bold" fill="#FDE68A" letter-spacing="1.4">ZAFKIEL // CHRONO-COMMIT MATRIX</text>
    <text x="232" y="51" class="mono" font-size="10" fill="#FDA4AF" opacity="0.9">SPIRIT POWER: {total} COMMITS  ·  ACTIVE STREAK: {cur_streak}d  ·  BEST: {longest}d  ·  PEAK: {max_day}/day</text>
    <text x="888" y="34" text-anchor="end" class="mono" font-size="10" fill="#A5B4FC" opacity="0.85">NIGHTMARE :: 0x0C</text>

    <g>{"".join(cells_svg)}</g>

    <g clip-path="url(#clipMatrix)">
      <g class="bullet-1">
        <line x1="224" y1="{lane_y[0]:.1f}" x2="292" y2="{lane_y[0]:.1f}" stroke="url(#bulletGold)" stroke-width="2.6" stroke-linecap="round"/>
        <circle cx="292" cy="{lane_y[0]:.1f}" r="3.2" fill="#FFFFFF"/>
      </g>
      <g class="bullet-2">
        <line x1="224" y1="{lane_y[1]:.1f}" x2="296" y2="{lane_y[1]:.1f}" stroke="url(#bulletRed)" stroke-width="2.4" stroke-linecap="round"/>
        <circle cx="224" cy="{lane_y[1]:.1f}" r="3" fill="#FDA4AF"/>
      </g>
      <g class="bullet-3">
        <line x1="224" y1="{lane_y[2]:.1f}" x2="286" y2="{lane_y[2]:.1f}" stroke="url(#bulletGold)" stroke-width="2.4" stroke-linecap="round"/>
        <circle cx="286" cy="{lane_y[2]:.1f}" r="3" fill="#FEF08A"/>
      </g>
    </g>

    <text x="232" y="190" class="mono" font-size="9.5" fill="#9CA3AF">I: ALEPH [ACCEL]  ·  IV: DALET [REWIND]  ·  XII: YUD BET [TIME-LEAP]</text>
    <text x="232" y="210" class="mono" font-size="9" fill="#6B7280">SYNCED {ts}  ·  USER: {USERNAME}</text>

    <g transform="translate(772, 181)">
      <text x="-8" y="9" text-anchor="end" class="mono" font-size="9" fill="#9CA3AF">INTENSITY</text>
      <rect x="0" y="0" width="10" height="10" rx="2" fill="#161421"/>
      <rect x="14" y="0" width="10" height="10" rx="2" fill="#581c35"/>
      <rect x="28" y="0" width="10" height="10" rx="2" fill="#9f1239"/>
      <rect x="42" y="0" width="10" height="10" rx="2" fill="#e11d48"/>
      <rect x="56" y="0" width="10" height="10" rx="2" fill="#fbbf24"/>
      <text x="74" y="9" class="mono" font-size="9" fill="#FDE68A">MAX</text>
    </g>

    <rect x="0.5" y="0.5" width="919" height="231" rx="12" ry="12" fill="none" stroke="#7F1D1D" stroke-opacity="0.75"/>
  </g>
</svg>
"""


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    cal = fetch_calendar()
    svg = build_svg(cal)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {OUTPUT_PATH} ({cal['totalContributions']} contributions)")


if __name__ == "__main__":
    main()
