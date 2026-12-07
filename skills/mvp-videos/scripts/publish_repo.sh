#!/bin/bash
# Push the generated project (OUT) to a PRIVATE GitHub repository with gh.
# Usage: publish_repo.sh OUT REPO_NAME ["description"] [--dry-run]
#   --dry-run  does everything (gitignore, secret scan, commit) except create the repo and push.
# Idempotent: if the repo already exists in your account, it only commits and pushes what is new.
# Never uploads .env, node_modules, dist, backups or keys; if it finds a secret, it stops.
set -u
OUT="${1:?Usage: publish_repo.sh OUT NAME [description] [--dry-run]}"; NAME="${2:?missing repository name}"
DESC="${3:-Project generated with the mvp-videos skill}"; DRY_RUN=0
for a in "$@"; do [ "$a" = "--dry-run" ] && DRY_RUN=1; done
[ "${3:-}" = "--dry-run" ] && DESC="Project generated with the mvp-videos skill"
cd "$OUT" || { echo "$OUT does not exist"; exit 2; }
NAME=$(echo "$NAME" | tr '[:upper:] ' '[:lower:]-' | tr -cd 'a-z0-9._-' | cut -c1-90)

# 1. Minimal .gitignore (missing lines are added)
touch .gitignore
for p in ".env" ".env.*" "!.env.example" "node_modules/" "dist/" "build/" "__pycache__/" "*.pyc" ".venv/" "venv/" \
         ".DS_Store" "*.log" "backups/" "*.dump" "*.sql.gz" "*.pem" "*.key" "id_rsa*" ".pytest_cache/" "coverage/"; do
  grep -qxF -- "$p" .gitignore || echo "$p" >> .gitignore
done

# 2. local git
[ -d .git ] || git init -q -b main
git add -A

# 3. secret scan of what is about to be uploaded
BAD=$(git diff --cached --name-only | grep -E '(^|/)\.env$|(^|/)\.env\.[^e]|\.pem$|\.key$|id_rsa' || true)
PAT='(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|AKIA[0-9A-Z]{16}|sk-(ant-|proj-)?[A-Za-z0-9_-]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|AIza[0-9A-Za-z_-]{35})'
FOUND=$(git diff --cached -U0 | grep -E '^\+' | grep -Eo "$PAT" | sort -u | sed -E 's/(.{8}).*/\1…/' || true)
if [ -n "$BAD" ] || [ -n "$FOUND" ]; then
  echo "STOP: there are secret files or values in what would be uploaded. Nothing was published."
  [ -n "$BAD" ] && echo "Files: $BAD"; [ -n "$FOUND" ] && echo "Values (truncated): $FOUND"
  git reset -q; exit 3
fi

# 3b. The README must say how to get in (ports, URLs and credentials)
if [ -f README.md ] && [ -f docker-compose.yml ] && echo "${COMMIT_MSG:-}" | grep -qiE "delivery|final|implemented" && ! grep -q "access:start" README.md; then
  echo "WARNING: the README has no access section; run scripts/readme_access.py before publishing."
fi

# 4. Commit (only if there are changes)
if ! git diff --cached --quiet; then
  git -c user.name="$(git config user.name || echo mvp)" -c user.email="$(git config user.email || echo mvp@local)" \
    commit -q -m "$(printf '%s\n\nCo-Authored-By: Claude <noreply@anthropic.com>' "${COMMIT_MSG:-Delivery: $DESC}")"
fi
echo "Commit: $(git log --oneline -1 2>/dev/null)"
echo "Files in the repo: $(git ls-files | wc -l | tr -d ' ')"

if [ "$DRY_RUN" = 1 ]; then echo "DRY RUN: the repo was not created and nothing was pushed (drop --dry-run)."; exit 0; fi

# 5. GitHub: create private or push to the existing one
command -v gh >/dev/null || { echo "gh is missing (GitHub CLI): the commit stayed local in $OUT"; exit 4; }
gh auth status >/dev/null 2>&1 || { echo "gh has no session: run 'gh auth login'. The commit stayed local."; exit 4; }
OWNER=$(gh api user -q .login)
if gh repo view "$OWNER/$NAME" >/dev/null 2>&1; then
  VIS=$(gh repo view "$OWNER/$NAME" --json visibility -q .visibility)
  [ "$VIS" = "PRIVATE" ] || { echo "STOP: $OWNER/$NAME exists and is $VIS; I will not push to a repo that is not private."; exit 5; }
  git remote get-url origin >/dev/null 2>&1 || git remote add origin "https://github.com/$OWNER/$NAME.git"
  git push -q -u origin HEAD:main || { echo "Push failed"; exit 6; }
else
  gh repo create "$OWNER/$NAME" --private --description "$DESC" --source . --remote origin --push >/dev/null || { echo "gh repo create failed"; exit 6; }
fi
VIS=$(gh repo view "$OWNER/$NAME" --json visibility,url -q '.visibility + " " + .url')
echo "REPO: $VIS"
