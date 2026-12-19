# Profile README dashboard

The profile README at the repository root combines live external widgets with a locally generated chart.

## Dashboard widgets

- GitHub Readme Stats: repository/account stats and language distribution.
- Streak Stats: contribution streaks.
- Activity Graph: contribution activity visualization.
- Skill Icons: compact technology/tool stack.
- Profile Views: lightweight visitor counter.
- Capsule Render: header/banner artwork.

These services render images at view time. Their uptime, caching and displayed metrics are controlled by their providers.

## Local chart

`scripts/profile_activity.py` counts commits in this repository over the previous 30 UTC days and renders `docs/commit-activity.svg`.

GitHub Actions runs daily at 22:23 UTC and can also be started manually from the Actions tab. It commits the generated SVG only when the image content changes.

## Setup notes

1. Open repository **Settings → Actions → General**.
2. Ensure workflows are enabled and the workflow has permission to write repository contents.
3. Check **Actions → Refresh profile dashboard** after the first scheduled or manual run.

The local chart counts commits in this profile repository, not all contributions across the GitHub account. The external widgets provide account-wide stats.
