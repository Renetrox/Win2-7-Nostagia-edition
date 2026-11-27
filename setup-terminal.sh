#!/usr/bin/env bash
# Preserve the original scripts' interactive terminal and exit status.
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
case "${1:-}" in
    install.sh|uninstall.sh|install-personalizer.sh) script="$1"; shift ;;
    *) echo "Invalid setup action." >&2; exit 2 ;;
esac
bash "$ROOT/$script" "$@"
result=$?
printf '\nExit status: %s\n' "$result"
if [ -t 0 ]; then
    read -r -p "Press Enter to close..." || true
fi
exit "$result"
