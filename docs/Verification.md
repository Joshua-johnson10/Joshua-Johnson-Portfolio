# Verification record

Checked December 10, 2026, using Django 5.2.20 and Python 3.12 in the execution environment.

## Completed

- Installed the pinned application dependencies.
- Applied migrations and created seven project records.
- Loaded all 14 public routes successfully through the Django test client.
- Verified category filtering, text search, and the empty search state.
- Verified missing project routes return 404.
- Verified anonymous admin access redirects to authentication.
- Used a temporary administrator inside a rolled-back transaction to verify project list and edit pages.
- Verified repeated seeding adds no duplicate projects and preserves an edited title.
- Verified every referenced project media file exists.
- Collected and processed static assets successfully with WhiteNoise storage.
- Verified production HTTPS redirects, HTTPS page responses, and the custom 404 page.
- Ran Django check --deploy without issues using production settings.
- Verified no missing model migrations.
- Inspected the three embedded posters. Video metadata identifies H.264 video and AAC audio, with a duration of 36.9 seconds.

## Pending or limited

- Desktop/mobile browser rendering, interactions, and video playback have not been verified. Local Chromium could not launch under the environment's socket restrictions; the separate cloud browser could not reach the local application.
- External Courtline and Learning Log links timed out from the execution environment. Their current deployment state remains unverified.
- The portfolio has not been pushed to GitHub or deployed to Render. GitHub authentication is unavailable in this environment.
- Windows execution is unverified.
- The initial free Render configuration uses SQLite with initial-content seeding. Administrator edits and accounts require a persistent database connection to survive filesystem resets.

The source package excludes the local database, collected static directory, credentials, virtual environments, and temporary verification accounts. Original assets are included under static/portfolio/media.
