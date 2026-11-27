#!/usr/bin/env python3
"""Graphical entry point for the existing Win2-7 installation scripts."""
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
MODES = [
    ("Assisted installation (existing terminal questions)", ()),
    ("Complete installation (online)", ("--full",)),
    ("Install and apply locally (offline)", ("--apply", "--offline")),
    ("Install resources only (offline)", ("--offline",)),
    ("Apply the Win2-7 panel with local components (offline)", ("--panel", "--offline")),
]
THEMES = ("Aerobird", "Aerobird-Blue")
ICONS = ("Windows-7", "Win2-7Libre", "Win2-7")

def install_args(mode, theme, icons):
    if not 0 <= mode < len(MODES) or theme not in THEMES or icons not in ICONS:
        raise ValueError("Invalid installer selection")
    return ["install.sh", *MODES[mode][1], "--theme", theme, "--icons", icons]

def terminal_command(args):
    runner = ["bash", str(ROOT / "setup-terminal.sh"), *args]
    terminal = shutil.which("xfce4-terminal")
    if terminal:
        return [terminal, "--execute", *runner]
    terminal = shutil.which("x-terminal-emulator")
    if terminal:
        return [terminal, "-e", *runner]
    raise RuntimeError("No supported terminal found. Run the corresponding script in a terminal.")

def main():
    if os.geteuid() == 0:
        raise SystemExit("Run the assistant as your desktop user, not with sudo.")
    import gi
    gi.require_version("Gtk", "3.0")
    from gi.repository import Gtk
    window = Gtk.Window(title="Win2-7 Transformation Pack — Nostalgia Edition")
    window.set_default_size(590, 410)
    window.connect("destroy", Gtk.main_quit)
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
    box.set_border_width(18)
    window.add(box)
    heading = Gtk.Label()
    heading.set_markup("<span size='x-large' weight='bold'>Win2-7 Transformation Pack</span>")
    heading.set_xalign(0)
    box.pack_start(heading, False, False, 0)
    subtitle = Gtk.Label(label="Nostalgia Edition — XFCE setup assistant", xalign=0)
    box.pack_start(subtitle, False, False, 0)
    notebook = Gtk.Notebook()
    box.pack_start(notebook, True, True, 0)
    grid = Gtk.Grid(column_spacing=12, row_spacing=12)
    grid.set_border_width(14)
    notebook.append_page(grid, Gtk.Label(label="Installation"))
    def choice(row, label, values, default=0):
        widget = Gtk.ComboBoxText()
        for value in values:
            widget.append_text(value)
        widget.set_active(default)
        widget.set_hexpand(True)
        grid.attach(Gtk.Label(label=label, xalign=0), 0, row, 1, 1)
        grid.attach(widget, 1, row, 1, 1)
        return widget
    mode = choice(0, "Mode", [m[0] for m in MODES])
    theme = choice(1, "Initial theme", THEMES)
    icons = choice(2, "Icons", ICONS)
    explanation = Gtk.Label(label="The original shell installer runs in a terminal. Its questions, sudo prompts, progress and error messages remain available.", xalign=0)
    explanation.set_line_wrap(True)
    grid.attach(explanation, 0, 3, 2, 1)
    install = Gtk.Button(label="Start installation")
    grid.attach(install, 0, 4, 2, 1)
    extra = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
    extra.set_border_width(14)
    notebook.append_page(extra, Gtk.Label(label="Personalization"))
    explanation = Gtk.Label(label="After installing the pack, install or update the optional manager to access the additional Aerobird themes and independent component selectors.", xalign=0)
    explanation.set_line_wrap(True)
    extra.pack_start(explanation, False, False, 0)
    install_manager = Gtk.Button(label="Install / update personalization manager")
    open_manager = Gtk.Button(label="Open installed personalization manager")
    extra.pack_start(install_manager, False, False, 0)
    extra.pack_start(open_manager, False, False, 0)
    restore = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
    restore.set_border_width(14)
    notebook.append_page(restore, Gtk.Label(label="Restore"))
    explanation = Gtk.Label(label="Runs the existing uninstaller and restores its original backup. If you applied experimental personalization, undo it separately first. The additional manager and imported themes are not removed by the original uninstaller.", xalign=0)
    explanation.set_line_wrap(True)
    restore.pack_start(explanation, False, False, 0)
    uninstall = Gtk.Button(label="Restore / uninstall original pack")
    restore.pack_start(uninstall, False, False, 0)
    status = Gtk.Label(xalign=0)
    status.set_line_wrap(True)
    box.pack_start(status, False, False, 0)
    def launch(args):
        try:
            subprocess.Popen(terminal_command(args), cwd=ROOT, start_new_session=True)
            status.set_text("Terminal opened. Check its output for progress and the final result.")
        except (OSError, RuntimeError) as exc:
            status.set_text(str(exc))
    def confirm_uninstall(_):
        dialog = Gtk.MessageDialog(transient_for=window, modal=True,
                                   message_type=Gtk.MessageType.WARNING,
                                   buttons=Gtk.ButtonsType.OK_CANCEL,
                                   text="Run the original uninstaller?")
        dialog.format_secondary_text("Restore the original backup. Undo any experimental personalization separately first.")
        response = dialog.run()
        dialog.destroy()
        if response == Gtk.ResponseType.OK:
            launch(["uninstall.sh"])
    def open_installed(_):
        path = Path.home() / ".local/bin/win2-7-personalizer"
        if not path.is_file():
            status.set_text("Install the personalization manager first.")
            return
        try:
            subprocess.Popen([str(path)], start_new_session=True)
            status.set_text("Personalization manager launched.")
        except OSError as exc:
            status.set_text(str(exc))
    install.connect("clicked", lambda _: launch(install_args(mode.get_active(), theme.get_active_text(), icons.get_active_text())))
    install_manager.connect("clicked", lambda _: launch(["install-personalizer.sh"]))
    open_manager.connect("clicked", open_installed)
    uninstall.connect("clicked", confirm_uninstall)
    window.show_all()
    Gtk.main()

if __name__ == "__main__":
    main()
