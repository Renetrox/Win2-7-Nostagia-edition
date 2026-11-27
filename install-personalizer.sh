#!/usr/bin/env bash
set -euo pipefail
[ "$(id -u)" -ne 0 ] || { echo "Run as the desktop user, without sudo." >&2; exit 1; }
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="$HOME/.local/share/win2-7-personalizer"
command -v xfconf-query >/dev/null || { echo "Install xfconf first." >&2; exit 1; }
/usr/bin/python3 -c 'import gi; gi.require_version("Gtk", "3.0"); from gi.repository import Gtk' || {
    echo "Install python3-gi and gir1.2-gtk-3.0." >&2; exit 1;
}
mkdir -p "$DEST/backgrounds" "$HOME/.local/bin" "$HOME/.local/share/applications"
install -m 644 "$ROOT/personalize.py" "$DEST/personalize.py"
install -m 644 "$ROOT/theme_profiles.py" "$DEST/theme_profiles.py"
install -m 644 "$ROOT"/Files/backgrounds/*.jpg "$DEST/backgrounds/"
cat > "$HOME/.local/bin/win2-7-personalizer" <<'EOF'
#!/bin/sh
exec /usr/bin/python3 "$HOME/.local/share/win2-7-personalizer/personalize.py" "$@"
EOF
chmod +x "$HOME/.local/bin/win2-7-personalizer"
printf '[Desktop Entry]\nType=Application\nName=Win2-7 Personalization\nComment=Choose desktop components independently\nExec="%s/.local/bin/win2-7-personalizer"\nIcon=preferences-desktop-theme\nCategories=Settings;DesktopSettings;\nTerminal=false\n' "$HOME" > "$HOME/.local/share/applications/win2-7-personalizer.desktop"
bash "$ROOT/import-aerobird.sh" "$ROOT/Files/gtk3-theme"
echo "Installed. Run: $HOME/.local/bin/win2-7-personalizer"
