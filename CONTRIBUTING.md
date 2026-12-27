# Contributing

Each `plugins/<product>/skills/<name>/SKILL.md` is the entry point for one Agent Skill. Keep the name identical to the directory, describe when to use it, and put the essential sequence and stop conditions in the entry point. Move detailed reference material into that skill's `references/` directory so it can be loaded when needed. Do not include real resumes, credentials, or private account data.

The jobOS workflows originate in [jobOS](https://github.com/unownone/jobos); Resume AI workflows originate in `unownone/resume-ai`. Check upstream changes and server behavior when updating a snapshot. Keep any project-specific prerequisites explicit.

Run `python3 scripts/validate.py` before opening a pull request. For an installer smoke test, run `npx skills@latest add . --list` and check the discovered skills. Document user-visible changes in `CHANGELOG.md`.

## Releasing

1. Update the changelog and synchronize the version fields in all product plugin manifests and marketplace entries that support them (Cursor marketplace entries do not accept a version field) when shipping new versions.
2. Run validation and the installer smoke test on the release commit.
3. Create a GitHub release with a `vMAJOR.MINOR.PATCH` tag pointing at that commit. The **Release** workflow can be run manually with a tag and target commit; review the generated release notes and publish the resulting draft.

Releases are snapshots; installing from the default branch can include newer, unreleased changes. Do not put secrets or personal data in release notes.

After staging plugin edits, run `sh scripts/package-plugins.sh` from the repository root and include the updated ZIPs in your change.
