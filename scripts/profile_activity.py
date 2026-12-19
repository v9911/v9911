#!/usr/bin/env python3
"""Render a compact 30-day commit activity chart as a README-friendly SVG."""
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "commit-activity.svg"
TODAY = datetime.now(timezone.utc).date()
START = TODAY - timedelta(days=29)

raw = subprocess.check_output(
    ["git", "log", "--since", START.isoformat(), "--until", (TODAY + timedelta(days=1)).isoformat(),
     "--date=short", "--pretty=format:%ad"],
    cwd=ROOT, text=True
)
counts = Counter(line.strip() for line in raw.splitlines() if line.strip())
days = [START + timedelta(days=i) for i in range(30)]
values = [counts[d.isoformat()] for d in days]
max_value = max(values, default=0) or 1

W, H = 960, 230
left, right, top, bottom = 38, 22, 38, 42
plot_w, plot_h = W - left - right, H - top - bottom
bar_gap = 7
bar_w = (plot_w - bar_gap * 29) / 30
bars = []
for i, (d, value) in enumerate(zip(days, values)):
    x = left + i * (bar_w + bar_gap)
    height = max(3, plot_h * value / max_value) if value else 3
    y = top + plot_h - height
    bars.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{height:.1f}" rx="4" fill="url(#bar)" opacity="{0.95 if value else 0.22}"><title>{d.isoformat()}: {value} commit(s)</title></rect>')

total = sum(values)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {W} {H}" role="img" aria-label="Commit activity over the last 30 days">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#111827"/><stop offset="1" stop-color="#0b0f16"/></linearGradient><linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbbf24"/><stop offset="1" stop-color="#f97316"/></linearGradient></defs>
<rect width="{W}" height="{H}" rx="18" fill="url(#bg)" stroke="#273244"/>
<text x="{left}" y="25" fill="#fb923c" font-family="Inter,Segoe UI,sans-serif" font-size="13" font-weight="700" letter-spacing="2">COMMIT ACTIVITY · LAST 30 DAYS</text>
<text x="{W-right}" y="25" text-anchor="end" fill="#e5e7eb" font-family="Inter,Segoe UI,sans-serif" font-size="13">{total} commits</text>
<line x1="{left}" y1="{top+plot_h}" x2="{W-right}" y2="{top+plot_h}" stroke="#374151" stroke-width="1"/>
{''.join(bars)}
<text x="{left}" y="{H-14}" fill="#9ca3af" font-family="Inter,Segoe UI,sans-serif" font-size="11">{START.strftime('%b %d')}</text>
<text x="{W-right}" y="{H-14}" text-anchor="end" fill="#9ca3af" font-family="Inter,Segoe UI,sans-serif" font-size="11">{TODAY.strftime('%b %d')}</text>
</svg>'''
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(svg, encoding="utf-8")
print(f"Wrote {OUT} — {total} commits in 30 days")
