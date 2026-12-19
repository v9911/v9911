# Profile README dashboard

The profile README is a rich, midnight-glass / amber dashboard with live account widgets and a locally generated activity chart.

## Dashboard widgets

- GitHub Readme Stats: repository/account stats and language distribution.
- Streak Stats: contribution streaks.
- Activity Graph: contribution activity visualization.
- Skill Icons: compact technology/tool stack.
- Profile Views: lightweight visitor counter.
- Capsule Render: custom profile banner.
- Local SVG chart: repository commit counts for the last 30 UTC days.

External widgets render at view time. Their uptime, caching and displayed metrics are controlled by their providers.

## Local chart

`scripts/profile_activity.py` counts commits in this repository over the previous 30 UTC days and renders `docs/commit-activity.svg`.

## Daily automation

GitHub Actions runs daily at 05:00 UTC (06:00 in Spain during winter; 07:00 during daylight-saving time) and can also be started manually. Each successful run:
1. Appends a UTC date and event to `data/heartbeat.csv`.
2. Selects a rotating improvement focus from `ROADMAP-1000.md` and writes `data/daily-focus.md` using `scripts/daily_focus.py`.
3. Regenerates the 30-day activity SVG.
4. Commits the chart, heartbeat and daily focus log. This is a tracking commit: the workflow selects and records a task but does not implement software changes automatically.

The local chart counts commits in this profile repository, not all contributions across the GitHub account. The external widgets provide account-wide stats.

## Setup notes

1. Open repository **Settings → Actions → General**.
2. Ensure workflows are enabled and have permission to write repository contents.
3. Check **Actions → Daily profile dashboard** after the first scheduled or manual run.
