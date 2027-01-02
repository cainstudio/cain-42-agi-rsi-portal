# Deployment and rollback
Source of truth for pages: cain-42-agi-rsi-portal (GitHub Pages, cainstudio.github.io). **cainstudio.online is NOT served from it**: it is served by Traefik (/opt/cain-traefik, Miami nginx static mirror ~3166 pages, Atlanta fallback). Publishing there is a separate owner-approved infrastructure step; nothing was deployed or changed (no DNS/infra edits).
Preview: `python3 -m http.server` in the portal repo. Rebuild: `python3 scripts/build_registry.py && python3 scripts/generate_readme.py && python3 scripts/sync_check.py && python3 scripts/validate_links.py && pytest tests`.
Note: build_registry.py reads the inventory from /tmp/cainstudio_public_repos.json (`gh api --paginate /users/cainstudio/repos`); data/repositories.json is committed so clean clones can run tests.
Rollback: revert/delete the PR branch; live site untouched. Before any mirror change, copy /opt/cain-traefik/mirror/site/index.html (dated backup) as done by the prior s18 backup.
