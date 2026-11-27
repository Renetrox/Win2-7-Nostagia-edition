#!/usr/bin/env python3
"""Win2-7 modular personalization for an existing XFCE session."""
import base64
import configparser
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

HOME = Path.home()
DATA = Path(__file__).resolve().parent
STATE = HOME / ".config/win2-7-personalizer"
JOURNAL = STATE / "last-change.json"
INI = HOME / ".config/xfcemenu/config.ini"
MENU = HOME / ".local/share/xfcemenu/themes"
THEMES = [HOME / ".themes", HOME / ".local/share/themes", Path("/usr/share/themes")]
ICONS = [HOME / ".icons", HOME / ".local/share/icons", Path("/usr/share/icons")]
SOUNDS = [HOME / ".local/share/sounds", Path("/usr/share/sounds")]
FIELDS = [
    ("gtk", "GTK theme", "xsettings", "/Net/ThemeName", "string"),
    ("wm", "Window decoration", "xfwm4", "/general/theme", "string"),
    ("icons", "Desktop icons", "xsettings", "/Net/IconThemeName", "string"),
    ("cursor", "Mouse cursor", "xsettings", "/Gtk/CursorThemeName", "string"),
    ("sound", "Desktop sound theme", "xsettings", "/Net/SoundThemeName", "string"),
    ("events", "Desktop event sounds", "xsettings", "/Net/EnableEventSounds", "bool"),
    ("feedback", "Input feedback sounds", "xsettings", "/Net/EnableInputFeedbackSounds", "bool"),
]
MENU_FIELDS = [
    ("menu", "Start menu", "theme", "menu_theme", "Menu"),
    ("button", "Start button (Kesú)", "theme", "button_theme", "Button"),
    ("menuicons", "Start menu icons", "theme", "icon_theme", "Icon"),
    ("menusound", "Start menu sound theme", "theme", "sound_theme", "Sound"),
    ("playsound", "Start menu sounds", "behavior", "play_sounds", None),
]

def run(*args, check=True):
    result = subprocess.run(args, text=True, capture_output=True, timeout=15)
    if check and result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or "Failed: " + args[0])
    return result

def query(channel, prop):
    result = run("xfconf-query", "-c", channel, "-p", prop, check=False)
    return result.stdout.rstrip("\n") if result.returncode == 0 else None

def properties(channel):
    return run("xfconf-query", "-c", channel, "-l").stdout.splitlines()

def write_property(channel, prop, kind, value):
    args = ["xfconf-query", "-c", channel, "-p", prop]
    current = query(channel, prop)
    if value is None:
        if current is not None:
            run(*args, "-r")
    elif current is None:
        run(*args, "-n", "-t", kind, "-s", value)
    else:
        run(*args, "-s", value)

def atomic_write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as out:
            out.write(content)
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)

def names(roots, predicate):
    return sorted({p.name for root in roots if root.is_dir()
                   for p in root.iterdir() if p.is_dir() and predicate(p)}, key=str.casefold)

def read_ini():
    cfg = configparser.ConfigParser(interpolation=None)
    if INI.is_file():
        cfg.read(INI, encoding="utf-8")
    return cfg

def panel_ids():
    return sorted({m.group(1) for p in properties("xfce4-panel")
                   if (m := re.match(r"^/panels/panel-(\d+)(?:/|$)", p))}, key=int)

def texture_options():
    return {p.stem.removeprefix("Panel_Win2-7"): str(p.resolve())
            for p in sorted((DATA / "panel").glob("Panel_*.png"))}

def discover():
    opts = {
        "gtk": names(THEMES, lambda p: (p / "gtk-3.0/gtk.css").is_file()),
        "wm": names(THEMES, lambda p: (p / "xfwm4/themerc").is_file()),
        "icons": names(ICONS, lambda p: (p / "index.theme").is_file() and not (p / "cursors").is_dir()),
        "cursor": names(ICONS, lambda p: (p / "cursors").is_dir()),
        "sound": names(SOUNDS, lambda p: (p / "index.theme").is_file()),
        "events": ["true", "false"], "feedback": ["true", "false"],
        "wallpaper": {p.name: str(p.resolve()) for p in sorted((DATA / "backgrounds").glob("*")) if p.suffix.lower() in (".jpg", ".jpeg", ".png")},
        "panel": panel_ids(), "texture": {"Use GTK theme": "", **texture_options()},
    }
    cfg = read_ini()
    for key, label, section, option, folder in MENU_FIELDS:
        root = MENU / folder if folder else MENU
        if key == "button":
            root = Path(os.path.expanduser(cfg.get("paths", "button_themes_dir", fallback=str(root))))
        opts[key] = names([root], lambda p: True) if folder else ["true", "false"]
        if not INI.is_file():
            opts[key] = []
    return opts

def restart_panel():
    run("xfce4-panel", "--restart")

def restore(snapshot):
    errors = []
    for channel, prop, kind, value in reversed(snapshot["properties"]):
        try:
            write_property(channel, prop, kind, value)
        except Exception as exc:
            errors.append(str(exc))
    if snapshot.get("ini") is not None:
        try:
            atomic_write(INI, base64.b64decode(snapshot["ini"]))
        except Exception as exc:
            errors.append(str(exc))
    if snapshot.get("button_changed"):
        try:
            restart_panel()
        except Exception as exc:
            errors.append(str(exc))
    if errors:
        raise RuntimeError("Incomplete rollback: " + "; ".join(errors))

def apply(selection, opts):
    changes = []
    for key, label, channel, prop, kind in FIELDS:
        value = selection.get(key)
        if value is not None:
            if value not in opts[key]:
                raise ValueError("Unavailable: " + label)
            changes.append((channel, prop, kind, value))
    wallpaper = selection.get("wallpaper")
    if wallpaper is not None:
        path = opts["wallpaper"][wallpaper]
        props = [p for p in properties("xfce4-desktop") if p.endswith(("/last-image", "/image-path"))]
        if not props:
            raise RuntimeError("XFCE has not published wallpaper properties.")
        changes.extend(("xfce4-desktop", p, "string", path) for p in props)
    texture = selection.get("texture")
    if texture is not None:
        panel = selection.get("panel")
        if panel not in panel_ids():
            raise ValueError("Select an existing panel first.")
        root = "/panels/panel-" + panel
        path = opts["texture"][texture]
        if path:
            changes.append(("xfce4-panel", root + "/background-image", "string", path))
        changes.append(("xfce4-panel", root + "/background-style", "uint", "2" if path else "0"))
    cfg = read_ini()
    menu_changes = []
    for key, label, section, option, folder in MENU_FIELDS:
        value = selection.get(key)
        if value is not None:
            if value not in opts[key] or not INI.is_file():
                raise ValueError("Unavailable: " + label)
            if cfg.get(section, option, fallback=None) != value:
                menu_changes.append((section, option, value))
    changes = [c for c in changes if query(c[0], c[1]) != c[3]]
    if not changes and not menu_changes:
        return False
    snapshot = {
        "properties": [[c, p, t, query(c, p)] for c, p, t, v in changes],
        "ini": base64.b64encode(INI.read_bytes()).decode("ascii") if menu_changes else None,
        "button_changed": any(k == "button_theme" for s, k, v in menu_changes),
    }
    # Write recovery information before touching the session.
    atomic_write(JOURNAL, json.dumps(snapshot, indent=2).encode())
    try:
        for c, p, t, v in changes:
            write_property(c, p, t, v)
        if menu_changes:
            from io import StringIO
            for section, option, value in menu_changes:
                if not cfg.has_section(section):
                    cfg.add_section(section)
                cfg.set(section, option, value)
            output = StringIO()
            cfg.write(output)
            atomic_write(INI, output.getvalue().encode())
        if snapshot["button_changed"]:
            restart_panel()
    except Exception as exc:
        try:
            restore(snapshot)
        except Exception as rollback:
            raise RuntimeError(str(exc) + "; " + str(rollback)) from exc
        raise
    return True

def main():
    import gi
    gi.require_version("Gtk", "3.0")
    from gi.repository import Gtk, GdkPixbuf
    if os.geteuid() == 0:
        raise SystemExit("Run as your desktop user, never as root.")
    opts = discover()
    window = Gtk.Window(title="Win2-7 Personalization")
    window.set_default_size(570, 470)
    window.connect("destroy", Gtk.main_quit)
    outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
    outer.set_border_width(14)
    window.add(outer)
    info = Gtk.Label(label="Choose components independently. Unchanged fields are never written.")
    info.set_line_wrap(True)
    outer.pack_start(info, False, False, 0)
    notebook = Gtk.Notebook()
    outer.pack_start(notebook, True, True, 0)
    combos = {}
    def page(title, fields):
        grid = Gtk.Grid(column_spacing=12, row_spacing=12)
        grid.set_border_width(14)
        notebook.append_page(grid, Gtk.Label(label=title))
        for i, (key, label) in enumerate(fields):
            text = Gtk.Label(label=label, xalign=0)
            combo = Gtk.ComboBoxText()
            combo.append_text("Keep current")
            for value in opts[key]:
                combo.append_text(value)
            combo.set_active(0)
            combo.set_sensitive(bool(opts[key]))
            combo.set_hexpand(True)
            grid.attach(text, 0, i, 1, 1)
            grid.attach(combo, 1, i, 1, 1)
            combos[key] = combo
        return grid
    page("Appearance", [(k, l) for k, l, c, p, t in FIELDS[:4]] + [("wallpaper", "Wallpaper (all workspaces)")])
    panel_page = page("Panel", [("panel", "Target panel ID"), ("texture", "Original texture")])
    preview = Gtk.Image()
    panel_page.attach(preview, 0, 2, 2, 1)
    def update_preview(combo):
        name = combo.get_active_text()
        path = opts["texture"].get(name)
        if path:
            try:
                preview.set_from_pixbuf(GdkPixbuf.Pixbuf.new_from_file_at_scale(path, 430, 58, True))
            except Exception:
                preview.clear()
        else:
            preview.clear()
    combos["texture"].connect("changed", update_preview)
    if len(opts["panel"]) == 1:
        combos["panel"].set_active(1)
    page("Start menu", [(k, l) for k, l, s, o, f in MENU_FIELDS])
    page("Sounds", [(k, l) for k, l, c, p, t in FIELDS[4:]])
    status = Gtk.Label(xalign=0)
    status.set_line_wrap(True)
    outer.pack_start(status, False, False, 0)
    row = Gtk.Box(spacing=8)
    outer.pack_start(row, False, False, 0)
    undo = Gtk.Button(label="Undo last change")
    button = Gtk.Button(label="Apply selected")
    close = Gtk.Button(label="Close")
    row.pack_start(undo, False, False, 0)
    row.pack_end(close, False, False, 0)
    row.pack_end(button, False, False, 0)
    undo.set_sensitive(JOURNAL.is_file())
    def on_apply(_):
        values = {k: c.get_active_text() for k, c in combos.items() if c.get_active() > 0}
        try:
            changed = apply(values, opts)
            status.set_text("Applied. The Start button may restart the panel." if changed else "No changes.")
            for key, combo in combos.items():
                if key != "panel":
                    combo.set_active(0)
        except Exception as exc:
            status.set_text(str(exc))
        undo.set_sensitive(JOURNAL.is_file())
    def on_undo(_):
        try:
            restore(json.loads(JOURNAL.read_text()))
            JOURNAL.unlink()
            status.set_text("Previous settings restored.")
        except Exception as exc:
            status.set_text(str(exc))
        undo.set_sensitive(JOURNAL.is_file())
    button.connect("clicked", on_apply)
    undo.connect("clicked", on_undo)
    close.connect("clicked", lambda _: window.destroy())
    window.show_all()
    Gtk.main()

if __name__ == "__main__":
    main()
