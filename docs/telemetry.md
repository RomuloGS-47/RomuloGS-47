# SacramentoOS // Profile Telemetry

This GitHub-hosted workflow renders two repository-local SVGs using Python's standard library, without third-party statistics services or a personal access token.

- Schedule: daily 09:17 UTC (06:17 Brasília), also manual dispatch and changes to the telemetry code.
- GitHub GraphQL supplies the contribution calendar (normally a rolling year; actual returned range shown on the cards) and follower count. The public REST repository listing supplies owned public repositories and their combined stars (including forks, excluding private repositories).
- The calendar can reflect anonymized restricted contributions if GitHub exposes those counts; it never publishes private repository names or content.
- Milestones are custom and recalculate over the returned calendar window: first contribution, 10 active days, 100 contributions, 7 consecutive active days. They are not official GitHub achievements.
- Current streak allows today to be incomplete. The best streak and active days are measured only in the returned calendar.
- All dates refer to the returned GitHub calendar, not necessarily the local timezone.
- An API error or invalid calendar fails the job before any generated asset is committed. The existing SVGs remain available.
- Only the two SVGs are committed by the workflow; no fabricated developer contributions or personal access tokens.
- Standard GitHub-hosted runner for a public repository. GitHub may delay scheduled runs or disable schedules after inactivity. A repository write-permission policy can also block publishing.

Manual refresh: Actions → SacramentoOS daily telemetry → Run workflow → main. Inspect the job if it fails.

Offline regression tests: `python3 -m unittest discover -s scripts -p 'test_*.py'`. Test data is isolated and synthetic. Do not publish fixture output.
