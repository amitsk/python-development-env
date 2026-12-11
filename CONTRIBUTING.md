# Contributing

Thanks for helping keep this guide accurate! Tutorials age quickly, so small
corrections—a stale flag, a dead link, a version bump—are genuinely valuable.

## Ways to contribute

- **Fix a typo or broken link.** Open a pull request; no issue needed.
- **Report a stale command or version.** Include the tool version you tested
  and the output you saw.
- **Suggest a chapter or section.** Open an issue describing who it helps and
  what it would cover.
- **Test the guide on your platform.** Windows, macOS and Linux differences in
  shell syntax are easy to miss.

## Local checks

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and the
checker binaries, then run:

```bash
python scripts/check_versions.py          # compare VERSIONS.md with upstream
npx markdownlint-cli2                     # Markdown style
lychee --config .lychee.toml './**/*.md'  # links and local files
typos                                     # spelling
```

- `lychee` and `typos` are standalone binaries; see their release pages if you
  do not already have them.
- `npx markdownlint-cli2` downloads the linter on first use.
- CI runs the same checks (`.github/workflows/docs.yml`) plus a monthly version
  audit (`.github/workflows/version-check.yml`).

## Updating a version

`VERSIONS.md` is the single source of truth. When a tool ships a new release:

1. Search the chapters for the old version string (for example `0.17.4`).
2. Update the prose, config snippets and CI examples together.
3. Update the row in `VERSIONS.md` and its **Last verified** date.
4. Run `python scripts/check_versions.py` and fix anything it reports.

If the version only appears in `VERSIONS.md`, you are done. If a chapter quotes
it, the chapter must change in the same pull request.

## Style notes

- One H1 per chapter, with the navigation line kept at the top.
- Label code fences and use relative links between chapters.
- Keep the existing voice: practical, concrete, and friendly to students.
- Prefer `uv` for new examples; mention `pip` only for legacy contexts.
- See [`AGENTS.md`](./AGENTS.md) for the repository layout and agent guidance.

## License

By contributing, you agree that your changes are released under the
[MIT License](./LICENSE).
