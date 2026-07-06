# Personal Codex Skills

This repository backs up personal Codex skills so they can be restored on a new Mac.

## Included Skills

- `academic-research-suite`

## Add Future Skills

After installing any new Codex skill locally, sync all personal installed skills into this repository:

```bash
python3 scripts/sync-installed-skills.py
git status
git add .
git commit -m "Add or update personal Codex skills"
git push
```

By default the sync script reads from `~/.codex/skills`, copies every directory that contains a `SKILL.md`, and skips system/internal directories such as `.system`.

## First Remote Setup

Create an empty GitHub repository named `personal-codex-skills`, then connect and push this local backup:

```bash
git remote add origin https://github.com/<your-github-username>/personal-codex-skills.git
git push -u origin main
```

## Install On A New Mac

Install one skill with Codex's skill installer:

```bash
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo <your-github-username>/personal-codex-skills \
  --path skills/academic-research-suite
```

Install multiple backed-up skills by repeating `--path`:

```bash
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo <your-github-username>/personal-codex-skills \
  --path skills/academic-research-suite \
  --path skills/another-skill
```

Restart Codex after installation so the new skill is loaded.
