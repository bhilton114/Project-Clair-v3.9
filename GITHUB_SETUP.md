# GitHub Setup Checklist

This repository package is prepared as a public-facing documentation repository. It does not contain the proprietary Project Clair implementation.

## Before creating the remote repository

1. Review `docs/PUBLIC_DISCLOSURE_POLICY.md`.
2. Run the publication guard:

```powershell
python .\scripts\publication_guard.py
```

Expected result:

```text
PUBLICATION GUARD: PASS
No blocked private paths or obvious secret patterns detected.
```

3. Review every screenshot using `docs/MEDIA_SAFETY_CHECKLIST.md` before adding it.
4. Confirm that no open-source license has been added unintentionally.
5. Confirm that you are comfortable making the selected documentation public from an intellectual-property perspective.

## Initialize Git locally

```powershell
git init
git branch -M main
git add .
python .\scripts\publication_guard.py
git status
git commit -m "Project Clair v3.9 public documentation foundation"
```

Do not continue if the publication guard fails or if `git status` shows any file you did not deliberately place in the public repository.

## Recommended GitHub repository name

```text
project-clair-v3.9
```

Recommended description:

```text
Public research documentation for Project Clair v3.9, a local-first governed cognitive architecture exploring bounded autonomy, governed memory, verification, and separation of generative capability from authoritative control.
```

## Create the GitHub remote with GitHub CLI

Run this only when you intentionally want the repository to become public:

```powershell
gh auth status
gh repo create project-clair-v3.9 --public --source . --remote origin --push
```

## Recommended repository settings after creation

- Default branch: `main`
- Issues: enabled
- Wiki: disabled
- Discussions: optional
- Releases: enabled when there is a real public release artifact
- Private vulnerability reporting: enable if available
- Branch protection/ruleset: require pull requests and successful `Publication Guard` checks before changes to `main` once the repository begins accepting external contributions
- License: do not add an open-source license unless that is a deliberate IP decision

## First publication review

Before the first public push, verify:

- README renders correctly
- Mermaid architecture diagram renders correctly
- all links are relative and valid
- no screenshots expose local paths or private information
- no proprietary source code is present
- no exact thresholds, policy tables, or reconstruction-enabling internals are present
- published test totals match the verified checkpoint evidence
