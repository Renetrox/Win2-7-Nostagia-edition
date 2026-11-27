#!/usr/bin/env bash
# Import themes from a trusted, already extracted upstream Aerobird archive.
set -euo pipefail
[ "$(id -u)" -ne 0 ] || { echo "Run without sudo." >&2; exit 1; }
[ "$#" -eq 1 ] && [ -d "$1" ] || { echo "Usage: $0 /path/to/extracted-aerobird" >&2; exit 2; }
SOURCE="$(cd "$1" && pwd)"
DEST="$HOME/.themes"
mkdir -p "$DEST"
count=0
while IFS= read -r -d '' dir; do
    name="$(basename "$dir")"
    case "$name" in [Aa]erobird*) ;; *) continue ;; esac
    [ -f "$dir/gtk-3.0/gtk.css" ] || continue
    # Refuse to overwrite even a symlink or an existing theme.
    if [ -e "$DEST/$name" ] || [ -L "$DEST/$name" ]; then
        printf 'Already installed; kept: %s\n' "$name"
        continue
    fi
    temp="$(mktemp -d "$DEST/.aerobird-import.XXXXXX")"
    if cp -a "$dir/." "$temp/" && mv -T -n "$temp" "$DEST/$name" && [ ! -e "$temp" ]; then
        printf 'Imported: %s\n' "$name"
        count=$((count+1))
    else
        rm -rf -- "$temp"
        printf 'Could not import: %s\n' "$name" >&2
        exit 1
    fi
done < <(find "$SOURCE" -maxdepth 4 -type d -iname 'Aerobird*' -print0)
printf 'New themes: %s. Restart the personalizer to refresh the catalog.\n' "$count"
