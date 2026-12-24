#!/usr/bin/env bash
set -euo pipefail
git init -q -b main
git config user.name Dev && git config user.email dev@example.com
printf '# Padaria\n\nSite institucional estático da padaria. Hospedado no GitHub Pages, sem servidor.\n' > README.md
printf '<h1>Padaria</h1><p>Entregamos só no bairro Centro.</p>\n' > index.html
git add . && git commit -qm "feat: site"
