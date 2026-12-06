#!/bin/bash
# Sube el proyecto generado (OUT) a un repositorio PRIVADO de GitHub con gh.
# Uso: publicar_repo.sh OUT NOMBRE_REPO ["descripción"] [--simular]
#   --simular  hace todo (gitignore, revisión de secretos, commit) menos crear el repo y empujar.
# Idempotente: si el repo ya existe en tu cuenta, solo hace commit y push de lo nuevo.
# Nunca sube .env, node_modules, dist, respaldos ni llaves; si encuentra un secreto, se detiene.
set -u
OUT="${1:?Uso: publicar_repo.sh OUT NOMBRE [descripción] [--simular]}"; NOMBRE="${2:?falta el nombre del repo}"
DESC="${3:-Proyecto generado con la skill mvp-videos}"; SIMULAR=0
for a in "$@"; do [ "$a" = "--simular" ] && SIMULAR=1; done
[ "${3:-}" = "--simular" ] && DESC="Proyecto generado con la skill mvp-videos"
cd "$OUT" || { echo "No existe $OUT"; exit 2; }
NOMBRE=$(echo "$NOMBRE" | tr '[:upper:] ' '[:lower:]-' | tr -cd 'a-z0-9._-' | cut -c1-90)

# 1. .gitignore mínimo (se agregan las líneas que falten)
touch .gitignore
for p in ".env" ".env.*" "!.env.example" "node_modules/" "dist/" "build/" "__pycache__/" "*.pyc" ".venv/" "venv/" \
         ".DS_Store" "*.log" "respaldos/" "backups/" "*.dump" "*.sql.gz" "*.pem" "*.key" "id_rsa*" ".pytest_cache/" "coverage/"; do
  grep -qxF -- "$p" .gitignore || echo "$p" >> .gitignore
done

# 2. git local
[ -d .git ] || git init -q -b main
git add -A

# 3. Revisión de secretos en lo que se va a subir
MAL=$(git diff --cached --name-only | grep -E '(^|/)\.env$|(^|/)\.env\.[^e]|\.pem$|\.key$|id_rsa' || true)
PAT='(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|AKIA[0-9A-Z]{16}|sk-(ant-|proj-)?[A-Za-z0-9_-]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|AIza[0-9A-Za-z_-]{35})'
HALLADOS=$(git diff --cached -U0 | grep -E '^\+' | grep -Eo "$PAT" | sort -u | sed -E 's/(.{8}).*/\1…/' || true)
if [ -n "$MAL" ] || [ -n "$HALLADOS" ]; then
  echo "ALTO: hay archivos o valores secretos en lo que se subiría. No se publicó nada."
  [ -n "$MAL" ] && echo "Archivos: $MAL"; [ -n "$HALLADOS" ] && echo "Valores (recortados): $HALLADOS"
  git reset -q; exit 3
fi

# 3b. El README debe decir cómo entrar (puertos, URLs y credenciales)
if [ -f README.md ] && [ -f docker-compose.yml ] && echo "${COMMIT_MSG:-}" | grep -qiE "entrega|final|implementad" && ! grep -q "accesos:inicio" README.md; then
  echo "AVISO: el README no tiene la sección de acceso; corre scripts/accesos_readme.py antes de publicar."
fi

# 4. Commit (solo si hay cambios)
if ! git diff --cached --quiet; then
  git -c user.name="$(git config user.name || echo mvp)" -c user.email="$(git config user.email || echo mvp@local)" \
    commit -q -m "$(printf '%s\n\nCo-Authored-By: Claude <noreply@anthropic.com>' "${COMMIT_MSG:-Entrega: $DESC}")"
fi
echo "Commit: $(git log --oneline -1 2>/dev/null)"
echo "Archivos en el repo: $(git ls-files | wc -l | tr -d ' ')"

if [ "$SIMULAR" = 1 ]; then echo "SIMULADO: no se creó el repo ni se empujó (quita --simular)."; exit 0; fi

# 5. GitHub: crear privado o empujar al existente
command -v gh >/dev/null || { echo "Falta gh (GitHub CLI): el commit quedó local en $OUT"; exit 4; }
gh auth status >/dev/null 2>&1 || { echo "gh sin sesión: corre 'gh auth login'. El commit quedó local."; exit 4; }
DUENO=$(gh api user -q .login)
if gh repo view "$DUENO/$NOMBRE" >/dev/null 2>&1; then
  VIS=$(gh repo view "$DUENO/$NOMBRE" --json visibility -q .visibility)
  [ "$VIS" = "PRIVATE" ] || { echo "ALTO: $DUENO/$NOMBRE existe y es $VIS; no empujo a un repo que no es privado."; exit 5; }
  git remote get-url origin >/dev/null 2>&1 || git remote add origin "https://github.com/$DUENO/$NOMBRE.git"
  git push -q -u origin HEAD:main || { echo "Falló el push"; exit 6; }
else
  gh repo create "$DUENO/$NOMBRE" --private --description "$DESC" --source . --remote origin --push >/dev/null || { echo "Falló gh repo create"; exit 6; }
fi
VIS=$(gh repo view "$DUENO/$NOMBRE" --json visibility,url -q '.visibility + " " + .url')
echo "REPO: $VIS"
