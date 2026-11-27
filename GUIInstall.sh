#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
if ! /usr/bin/python3 -c 'import gi; gi.require_version("Gtk", "3.0"); from gi.repository import Gtk' 2>/dev/null; then
    echo "GTK3 Python bindings unavailable. Use bash \"$ROOT/install.sh\" directly, or install python3-gi and gir1.2-gtk-3.0."
    exit 1
fi
exec /usr/bin/python3 "$ROOT/setup_gui.py"
