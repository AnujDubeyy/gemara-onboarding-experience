#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)/smriti-assessment"

cd "${1:-$HOME/gemara}"

for item in \
  ControlCatalog:control-catalog.yaml \
  Policy:policy.yaml \
  EvaluationLog:evaluation-log.json \
  EnforcementLog:enforcement-log.yaml \
  AuditLog:audit-log.yaml
do
    schema="${item%%:*}"
    file="${item#*:}"
    cue vet -c -d "#$schema" . "$DIR/$file"
    echo "PASS: $schema"
done
