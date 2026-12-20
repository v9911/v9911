#!/usr/bin/env python3
"""Generate a responsive, dark/amber 30-day commit activity chart as SVG."""
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
import subprocess
import html

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "commit-activity.svg"
TODAY = datetime.now(timezone.utc).date()
START = TODAY - timedelta(days=29)

raw = subprocess.check_output(
    [
        "git", "log",
        "--since", START.isoformat(),
        "--until", (TODAY + timedelta(days=1)).isoformat(),
        "--date=short", "--pretty=format:%ad",
    ],
    cwd=ROOT, text=True,
)
counts = Counter(line.strip() for line in raw.splitlines() if line.strip())
days = [START + timedelta(days=i) for i in range(30)]
values = [counts[d.isoformat()] for d in days]
total = sum(values)
active_days = sum(value > 0 for value in values)
peak = max(values, default=0)

W, H = 1080, 300
left, right, top, bottom = 40, 40, 72, 54
plot_w, plot_h = W - left - right, H - top - bottom
gap = 8
bar_w = (plot_w - gap * 29) / 30
scale = max(peak, 1)
bars = []

for i, (day, value) in enumerate(zip(days, values)):
    x = left + i * (bar_w + gap)
    bar_h = max(4, plot_h * value / scale) if value else 4
    y = top + plot_h - bar_h
    opacity = "1" if value else "0.18"
    bars.append(
        f'<rect x="{x:.2f}" y="{y:.2f}" width="{bar_w:.2f}" height="{bar_h:.2f}" '
        f'rx="4" fill="url(#bar)" opacity="{opacity}">'
        f'<title>{html.escape(day.isoformat())}: {value} commit(s)</title></rect>'
    )

start_label = START.strftime("%b %d")
today_label = TODAY.strftime("%b %d")
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {W} {H}" role="img" aria-label="Repository commit activity over the last 30 days: {total} commits across {active_days} active days">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#111827"/><stop offset="1" stop-color="#080c13"/></linearGradient>
  <linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbbf24"/><stop offset="1" stop-color="#f97316"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" rx="22" fill="url(#bg)" stroke="#273244"/>
<text x="{left}" y="30" fill="#fb923c" font-family="Inter,Segoe UI,sans-serif" font-size="13" font-weight="700" letter-spacing="2">REPOSITORY ACTIVITY</text>
<text x="{left}" y="53" fill="#9ca3af" font-family="Inter,Segoe UI,sans-serif" font-size="12">LAST 30 DAYS · UTC</text>
<g font-family="Inter,Segoe UI,sans-serif">
  <text x="{W-right}" y="31" text-anchor="end" fill="#f9fafb" font-size="22" font-weight="700">{total}</text>
  <text x="{W-right}" y="51" text-anchor="end" fill="#9ca3af" font-size="11">COMMITS</text>
  <text x="{W-right-125}" y="31" text-anchor="end" fill="#fbbf24" font-size="22" font-weight="700">{active_days}</text>
  <text x="{W-right-125}" y="51" text-anchor="end" fill="#9ca3af" font-size="11">ACTIVE DAYS</text>
</g>
<line x1="{left}" y1="{top+plot_h}" x2="{W-right}" y2="{top+plot_h}" stroke="#374151" stroke-width="1"/>
{''.join(bars)}
<text x="{left}" y="{H-18}" fill="#9ca3af" font-family="Inter,Segoe UI,sans-serif" font-size="12">{start_label}</text>
<text x="{W-right}" y="{H-18}" text-anchor="end" fill="#9ca3af" font-family="Inter,Segoe UI,sans-serif" font-size="12">{today_label}</text>
</svg>
'''
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(svg, encoding="utf-8")
print(f"Generated {OUT}: {total} commits, {active_days} active days, peak {peak}/day")
