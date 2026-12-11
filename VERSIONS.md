# Toolchain Versions

This file is the single source of truth for the versions referenced in the guide.
Update it whenever you refresh a chapter, and run the automated check before opening a PR:

```bash
python scripts/check_versions.py
```

The `Check` column drives `scripts/check_versions.py`:

- `pypi:<package>` compares against the latest release on PyPI.
- `github:<owner>/<repo>` compares against the latest GitHub release tag.
- `manual` is skipped (used for Python, uv, and runtime identifiers that need human judgment).

| Component | Version used in guide | Check | Last verified |
|---|---|---|---|
| Python | `3.15.3` (current stable); 3.14 in examples; floor 3.13 | manual | 2026-12-10 |
| uv | `0.13+` (latest 0.13.14) | manual | 2026-12-10 |
| Ruff | `0.17.7` | pypi:ruff | 2026-12-10 |
| ty | `1.4.0` | pypi:ty | 2026-12-10 |
| pytest | `9.2.0` | pypi:pytest | 2026-12-10 |
| pytest-cov | `7.1.0` | pypi:pytest-cov | 2026-12-10 |
| pre-commit | `4.7.0` | pypi:pre-commit | 2026-12-10 |
| FastAPI | `0.167.0` | pypi:fastapi | 2026-12-10 |
| SQLModel | `0.0.50` | pypi:sqlmodel | 2026-12-10 |
| SQLAlchemy | `2.1.10` | pypi:sqlalchemy | 2026-12-10 |
| Alembic | `1.20.1` | pypi:alembic | 2026-12-10 |
| Loguru | `0.8.0` | pypi:loguru | 2026-12-10 |
| structlog | `26.1.0` | pypi:structlog | 2026-12-10 |
| Typer | `0.29.3` | pypi:typer | 2026-12-10 |
| Rich | `15.0.0` | pypi:rich | 2026-12-10 |
| HTTPX | `0.29.0` | pypi:httpx | 2026-12-10 |
| AWS Lambda Powertools | `3.41.0` | pypi:aws-lambda-powertools | 2026-12-10 |
| moto | `5.2.7` | pypi:moto | 2026-12-10 |
| AWS Lambda runtime | `python3.15` | manual | 2026-12-10 |
| actions/checkout | `v7` (7.0.1) | github:actions/checkout | 2026-12-10 |
| astral-sh/setup-uv | `v10.4.2` | github:astral-sh/setup-uv | 2026-12-10 |
| actions/setup-python | `v7` (7.1.0) | github:actions/setup-python | 2026-12-10 |
| codecov/codecov-action | `v7` (7.1.1) | github:codecov/codecov-action | 2026-12-10 |
| aws-actions/setup-sam | `v3` | github:aws-actions/setup-sam | 2026-12-10 |
| aws-actions/configure-aws-credentials | `v6` (6.3.2) | github:aws-actions/configure-aws-credentials | 2026-12-10 |
| pypa/gh-action-pypi-publish | `v1.14.3` | github:pypa/gh-action-pypi-publish | 2026-12-10 |
| ruff-pre-commit | `v0.17.7` | github:astral-sh/ruff-pre-commit | 2026-12-10 |
| lychee-action (docs CI) | `v2.9.0` | github:lycheeverse/lychee-action | 2026-12-10 |
| markdownlint-cli2-action (docs CI) | `v25.1.0` | github:DavidAnson/markdownlint-cli2-action | 2026-12-10 |
| typos (docs CI) | `v1.53.0` | github:crate-ci/typos | 2026-12-10 |

## Notes

- **Python:** patch releases ship every two months. Quote the current patch in prose only when the guide makes a point about it; prefer "3.15.x" otherwise.
- **Major-version action pins** (`v7`, `v3`, `v6`) follow the upstream major tag. The checker compares only the major component for those rows.
- **Full-version action pins** (`v10.4.2`, `v1.14.3`) must match exactly; `setup-uv` does not publish moving major tags.
- **uv 0.13+** is required for `uv check`, `uv format`, `uv audit`, and `uv workspace`.
