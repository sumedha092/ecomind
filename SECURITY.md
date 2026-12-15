# Security scan (Snyk)

`snyk test --file=requirements.txt --package-manager=pip` on 2026-12-15:

- Before: 17 open issues (2 critical, 5 high, 9 medium, 1 low), all in transitive dependencies of cognee and fastembed.
- Fixed: gunicorn (pinned >= 27.0.0, the Snyk fixed version). Upgraded loguru, orjson, httpx, pillow, pyyaml, setuptools, litellm to their latest releases.
- After: 16 open. The rest (orjson, httpx, litellm, pyyaml, pillow, setuptools, loguru) have no fixed version published yet; we are on the latest release of each.
- App hardening: secrets live only in `.env` (gitignored), the server binds to localhost, and user text is HTML-escaped before it is shown in the UI.
- Snyk Code (SAST) is not enabled on our free org, so only the dependency scan ran.
