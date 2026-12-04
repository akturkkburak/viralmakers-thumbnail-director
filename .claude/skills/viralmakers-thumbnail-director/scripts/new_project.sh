#!/usr/bin/env bash
# new_project.sh <slug>  -> projects/YYYY-MM-DD_<slug>/ with the standard layout
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
P="$ROOT/projects/$(date +%F)_$1"
mkdir -p "$P"/{references/img,prompts,generations,final,qc}
[ -f "$P/DELIVERY.md" ] || cp "$ROOT/references/templates/DELIVERY.template.md" "$P/DELIVERY.md"
[ -f "$P/research-report.md" ] || cp "$ROOT/references/templates/research-report.template.md" "$P/research-report.md"
echo "$P"
