# AGENTS.md

Guidance for AI coding agents (and humans) working on this repository.

## What this repository is

A documentation-only guide: 16 Markdown chapters plus a README, four PNG assets
and a small maintenance script. There is no Python package to build, test or
deploy. The "product" is accurate prose and working, copy-pasteable commands.

## Layout

| Path | Purpose |
|---|---|
| `README.md` | Landing page, roadmap, table of contents |
| `01-…` to `16-…` | Chapters, read in order for the core track |
| `VERSIONS.md` | Single source of truth for pinned tool and action versions |
| `scripts/check_versions.py` | Compares `VERSIONS.md` with PyPI/GitHub releases |
| `.github/workflows/docs.yml` | Markdown lint, link check, spelling, script compile |
| `.github/workflows/version-check.yml` | Monthly version-drift issue |
| `assets/` | Hero and chapter illustrations (PNG only) |

## Editing rules

- Keep exactly one `#` H1 per chapter and preserve the previous/back/next
  navigation line at the top of every chapter.
- Use relative links between chapters (`./07-unit-testing.md`) and descriptive
  link text. Do not link to `main` branch files that may move.
- Label every fenced code block with its language (`python`, `bash`, `yaml`,
  `toml`, `json`, `text`, `mermaid`).
- Use GitHub alerts (`> [!NOTE]`, `> [!TIP]`, `> [!WARNING]`,
  `> [!IMPORTANT]`) for callouts. Leave a blank line between stacked alerts.
- Keep prose in the guide's existing voice: concrete, a little irreverent, and
  focused on *why* a tool earns its place.
- Update `VERSIONS.md` in the same pull request whenever you change a pinned
  version. Then run `python scripts/check_versions.py`.
- Prefer `uv` commands in new examples; show `pip` only when explaining legacy
  projects.
- Do not commit virtual environments, caches or generated build output.

## Verification before opening a pull request

```bash
python scripts/check_versions.py          # upstream version drift
npx markdownlint-cli2                     # Markdown style
lychee --config .lychee.toml './**/*.md'  # links (including local files)
typos                                     # spelling
python -m py_compile scripts/check_versions.py
```

All four checks also run in CI on every pull request.

## When a tool changes

1. Check the upstream release notes and the tool's current CLI help.
2. Update every chapter that mentions the old behaviour, not just one example.
3. Update `VERSIONS.md` with the new version and today's date.
4. Run the verification commands above.
