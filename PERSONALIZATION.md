# Experimental modular personalizer

Run in an existing XFCE session, without sudo:

```bash
bash install-personalizer.sh
~/.local/bin/win2-7-personalizer
```

Install the regular pack first if you need its GTK, XFWM, menu, cursor or sound resources.
The personalizer detects installed themes, including Aerobird variants if installed under distinct names.
It does not manufacture color variants or modify GTK CSS. GTK and XFWM selections are independent.
Menu, button, menu icons and menu sounds use Angujanú's configuration; changing the button restarts XFCE Panel so Kesú reloads it.
Original panel textures come from Files/gtk-theme/Win2-7(Pixmap)/gtk-2.0/Panel at commit 40c9ea85ecaab54ec8fa8d258d69186e63a75988.
No panel layout or Docklike configuration is overwritten. Select the target panel by ID; only its background is changed.
Wallpapers apply to existing XFCE wallpaper properties across workspaces.
Sound settings use XFCE event/input-feedback preferences; actual playback depends on the application's support.
"Keep current" leaves a component unchanged. Undo restores the most recent transaction only, including the previous menu configuration file if changed. Undo before manually editing that file or removing the manager. The recovery file is ~/.config/win2-7-personalizer/last-change.json.
This is a separate experimental installer; the regular install.sh and uninstall.sh are unchanged. No root privileges needed.
To remove the manager, first use Undo if desired, then remove ~/.local/bin/win2-7-personalizer and ~/.local/share/applications/win2-7-personalizer.desktop. Keep ~/.local/share/win2-7-personalizer while its panel textures or wallpapers are active.
Requires Python 3.9+, PyGObject GTK3 and xfconf-query. Visual validation in a real XFCE session is still required.
