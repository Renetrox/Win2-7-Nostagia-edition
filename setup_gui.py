#!/usr/bin/env python3
"""Graphical entry point for the existing Win2-7 installation scripts."""
import os
import locale
from pathlib import Path
import shutil
import subprocess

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
    from gi.repository import Gtk, Gdk, GdkPixbuf
    language = (locale.getlocale()[0] or "").lower()
    spanish = language.startswith("es")
    def tr(en, es):
        return es if spanish else en
    art = ROOT / "Files/setup-art"

    def banner(filename, height, content, crop=False):
        """Paint historical artwork at the allocated size, with a CSS fallback."""
        overlay = Gtk.Overlay()
        canvas = Gtk.DrawingArea()
        canvas.set_size_request(-1, height)
        pix = None
        try:
            pix = GdkPixbuf.Pixbuf.new_from_file(str(art / filename))
            if crop:
                # Keep the original aspect and use the upper area as a header.
                pix = pix.new_subpixbuf(0, 0, pix.get_width(), min(125, pix.get_height()))
        except Exception:
            pass
        def draw(widget, cr):
            w, h = widget.get_allocated_width(), widget.get_allocated_height()
            if pix is None:
                cr.set_source_rgb(0.03, 0.23, 0.39)
                cr.paint()
            else:
                cr.save()
                cr.scale(w / pix.get_width(), h / pix.get_height())
                Gdk.cairo_set_source_pixbuf(cr, pix, 0, 0)
                cr.paint()
                cr.restore()
            return False
        canvas.connect("draw", draw)
        overlay.add(canvas)
        overlay.add_overlay(content)
        return overlay
    window = Gtk.Window(title="Win2-7 Transformation Pack — Nostalgia Edition")
    window.set_default_size(580, 480)
    window.connect("destroy", Gtk.main_quit)
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
    box.set_spacing(0)
    window.add(box)
    # Scope the classic installer styling to this window only.
    window.set_name("win27-setup")
    css = Gtk.CssProvider()
    css.load_from_data(b"""#win27-setup .setup-body { background-color: #ffffff; background-image: none; color: #222222; }\n#win27-setup .setup-body label { color: #222222; }\n#win27-setup .setup-footer { background-color: #eeeeee; background-image: none; border-top: 1px solid #a6a6a6; padding: 7px; }\n""")
    Gtk.StyleContext.add_provider_for_screen(window.get_screen(), css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
    header = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
    header.set_margin_start(14)
    header.set_margin_end(14)
    header.set_valign(Gtk.Align.CENTER)
    heading = Gtk.Label(xalign=1)
    heading.set_markup("<span foreground='#f3d478' size='x-large' weight='bold'>Win2-7 Transformation Pack</span>")
    header.pack_start(heading, False, False, 0)
    subtitle = Gtk.Label(xalign=1)
    subtitle.set_markup("<span foreground='#e1f4ff' size='small'>" + tr("Nostalgia Edition — XFCE setup", "Nostalgia Edition — Instalación XFCE") + "</span>")
    header.pack_start(subtitle, False, False, 0)
    box.pack_start(banner("background.gif", 62, header, crop=True), False, False, 0)
    line = Gtk.DrawingArea()
    line.set_size_request(-1, 3)
    def draw_line(widget, cr):
        cr.set_source_rgb(0.88, 0.66, 0.26)
        cr.paint()
        return False
    line.connect("draw", draw_line)
    box.pack_start(line, False, False, 0)
    body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
    body.set_border_width(12)
    body.get_style_context().add_class("setup-body")
    box.pack_start(body, True, True, 0)
    notebook = Gtk.Notebook()
    body.pack_start(notebook, True, True, 0)
    notebook.set_show_tabs(False)
    notebook.set_show_border(False)
    welcome = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
    welcome.set_border_width(16)
    notebook.append_page(welcome, Gtk.Label(label=tr("Welcome", "Bienvenida")))
    intro = Gtk.Label(xalign=0)
    intro.set_markup("<span size='x-large' weight='bold'>" + tr("Welcome to Win2-7 Setup", "Bienvenido a Win2-7") + "</span>")
    welcome.pack_start(intro, False, False, 0)
    intro = Gtk.Label(label=tr("Choose an action to transform or restore your XFCE desktop.", "Elige una acción para transformar o restaurar tu escritorio XFCE."), xalign=0)
    intro.set_line_wrap(True)
    welcome.pack_start(intro, False, False, 0)
    for index, label in enumerate([
        tr("Install Transformation Pack", "Instalar Transformation Pack"),
        tr("Personalize your desktop", "Personalizar el escritorio"),
        tr("Restore your desktop", "Restaurar el escritorio"),
    ], 1):
        action = Gtk.Button(label=label)
        action.connect("clicked", lambda _, page=index: notebook.set_current_page(page))
        welcome.pack_start(action, False, False, 0)
    grid = Gtk.Grid(column_spacing=12, row_spacing=6)
    grid.set_border_width(8)
    notebook.append_page(grid, Gtk.Label(label=tr("Installation", "Instalación")))
    def choice(row, label, values, default=0):
        widget = Gtk.ComboBoxText()
        for value in values:
            widget.append_text(value)
        widget.set_active(default)
        widget.set_hexpand(True)
        grid.attach(Gtk.Label(label=label, xalign=0), 0, row, 1, 1)
        grid.attach(widget, 1, row, 1, 1)
        return widget
    mode_labels = [m[0] for m in MODES] if not spanish else ["Instalación asistida (preguntas en terminal)", "Instalación completa (online)", "Instalar y activar (offline)", "Instalar solo recursos (offline)", "Aplicar panel con componentes locales (offline)"]
    mode_heading = Gtk.Label(xalign=0)
    mode_heading.set_markup("<b>" + tr("Installation mode", "Modo de instalación") + "</b>")
    grid.attach(mode_heading, 0, 0, 2, 1)
    radios = []
    for i, label in enumerate(mode_labels):
        radio = Gtk.RadioButton.new_with_label_from_widget(radios[0] if radios else None, label)
        radios.append(radio)
        grid.attach(radio, 0, i + 1, 2, 1)
    radios[0].set_active(True)
    grid.attach(Gtk.Separator(orientation=Gtk.Orientation.HORIZONTAL), 0, 6, 2, 1)
    theme = choice(7, tr("Initial theme", "Tema inicial"), THEMES)
    icons = choice(8, tr("Icons", "Iconos"), ICONS)
    explanation = Gtk.Label(label=tr("The original shell installer runs in a terminal. Its questions, sudo prompts, progress and error messages remain available.", "El instalador actual se ejecuta en una terminal. Conserva las preguntas, solicitudes de sudo, progreso y mensajes de error."), xalign=0)
    explanation.set_line_wrap(True)
    grid.attach(explanation, 0, 9, 2, 1)
    install = Gtk.Button(label=tr("Start installation", "Iniciar instalación"))
    grid.attach(install, 0, 10, 2, 1)
    extra = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
    extra.set_border_width(14)
    notebook.append_page(extra, Gtk.Label(label=tr("Personalization", "Personalización")))
    explanation = Gtk.Label(label=tr("After installing the pack, install or update the optional manager to access the additional Aerobird themes and independent component selectors.", "Tras instalar el pack, instala o actualiza el administrador opcional para acceder a los temas Aerobird y selectores independientes."), xalign=0)
    explanation.set_line_wrap(True)
    extra.pack_start(explanation, False, False, 0)
    install_manager = Gtk.Button(label=tr("Install / update personalization manager", "Instalar / actualizar personalización"))
    open_manager = Gtk.Button(label=tr("Open installed personalization manager", "Abrir administrador de personalización"))
    extra.pack_start(install_manager, False, False, 0)
    extra.pack_start(open_manager, False, False, 0)
    restore = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
    restore.set_border_width(14)
    notebook.append_page(restore, Gtk.Label(label=tr("Restore", "Restaurar")))
    explanation = Gtk.Label(label=tr("Runs the existing uninstaller and restores its original backup. If you applied experimental personalization, undo it separately first. The additional manager and imported themes are not removed by the original uninstaller.", "Ejecuta el desinstalador actual y restaura su respaldo. Deshaz antes la personalización experimental. El desinstalador original no elimina los temas importados ni el administrador adicional."), xalign=0)
    explanation.set_line_wrap(True)
    restore.pack_start(explanation, False, False, 0)
    uninstall = Gtk.Button(label=tr("Restore / uninstall original pack", "Restaurar / desinstalar pack original"))
    restore.pack_start(uninstall, False, False, 0)
    status = Gtk.Label(xalign=0)
    status.set_line_wrap(True)
    body.pack_start(status, False, False, 0)
    navigation = Gtk.Box(spacing=8)
    navigation.set_margin_start(14)
    navigation.set_margin_end(14)
    navigation.set_valign(Gtk.Align.CENTER)
    branding = Gtk.Label(xalign=0)
    branding.set_text(tr("Nostalgia Edition", "Nostalgia Edition"))
    navigation.pack_start(branding, True, True, 0)
    def nav_button(label, asset=None):
        button = Gtk.Button(label=label)
        if asset and (art / asset).is_file():
            button.set_image(Gtk.Image.new_from_file(str(art / asset)))
            button.set_always_show_image(True)
        navigation.pack_start(button, False, False, 0)
        return button
    back = nav_button(tr("Back", "Atrás"), "Back.gif")
    next_button = nav_button(tr("Next", "Siguiente"), "Forward.gif")
    next_button.set_image_position(Gtk.PositionType.RIGHT)
    for button in (back, next_button):
        button.set_size_request(88, -1)
    close = nav_button(tr("Close", "Cerrar"))
    close.set_size_request(88, -1)
    def sync_navigation(_, page, index):
        back.set_sensitive(index > 0)
        next_button.set_sensitive(index < notebook.get_n_pages() - 1)
    notebook.connect("switch-page", sync_navigation)
    back.connect("clicked", lambda _: notebook.set_current_page(max(0, notebook.get_current_page() - 1)))
    next_button.connect("clicked", lambda _: notebook.set_current_page(min(notebook.get_n_pages() - 1, notebook.get_current_page() + 1)))
    close.connect("clicked", lambda _: window.destroy())
    navigation.get_style_context().add_class("setup-footer")
    box.pack_end(navigation, False, False, 0)
    back.set_sensitive(False)
    def launch(args):
        try:
            subprocess.Popen(terminal_command(args), cwd=ROOT, start_new_session=True)
            status.set_text(tr("Terminal opened. Check its output for progress and the final result.", "Terminal abierta. Consulta el progreso y el resultado allí."))
        except (OSError, RuntimeError) as exc:
            status.set_text(str(exc))
    def confirm_uninstall(_):
        dialog = Gtk.MessageDialog(transient_for=window, modal=True,
                                   message_type=Gtk.MessageType.WARNING,
                                   buttons=Gtk.ButtonsType.OK_CANCEL,
                                   text=tr("Run the original uninstaller?", "¿Ejecutar el desinstalador original?"))
        dialog.format_secondary_text(tr("Restore the original backup. Undo any experimental personalization separately first.", "Restaura el respaldo original. Deshaz antes los cambios experimentales."))
        response = dialog.run()
        dialog.destroy()
        if response == Gtk.ResponseType.OK:
            launch(["uninstall.sh"])
    def open_installed(_):
        path = Path.home() / ".local/bin/win2-7-personalizer"
        if not path.is_file():
            status.set_text(tr("Install the personalization manager first.", "Instala primero el administrador de personalización."))
            return
        try:
            subprocess.Popen([str(path)], start_new_session=True)
            status.set_text(tr("Personalization manager launched.", "Administrador de personalización abierto."))
        except OSError as exc:
            status.set_text(str(exc))
    install.connect("clicked", lambda _: launch(install_args(next(i for i, radio in enumerate(radios) if radio.get_active()), theme.get_active_text(), icons.get_active_text())))
    install_manager.connect("clicked", lambda _: launch(["install-personalizer.sh"]))
    open_manager.connect("clicked", open_installed)
    uninstall.connect("clicked", confirm_uninstall)
    window.show_all()
    Gtk.main()

if __name__ == "__main__":
    main()
