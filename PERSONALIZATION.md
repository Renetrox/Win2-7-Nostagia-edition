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
The working XFCE panel is preserved exactly. The personalizer does not write panel background, layout, or Docklike settings. Historical GNOME 2 textures are not installed or offered as XFCE panel themes. GTK theme changes can still affect the panel's inherited appearance.
Wallpapers apply to existing XFCE wallpaper properties across workspaces.
Sound settings use XFCE event/input-feedback preferences; actual playback depends on the application's support.
"Keep current" leaves a component unchanged. Undo restores the most recent transaction only, including the previous menu configuration file if changed. Undo before manually editing that file or removing the manager. The recovery file is ~/.config/win2-7-personalizer/last-change.json.
This is a separate experimental installer; the regular install.sh and uninstall.sh are unchanged. No root privileges needed.
To remove the manager, first use Undo if desired, then remove ~/.local/bin/win2-7-personalizer and ~/.local/share/applications/win2-7-personalizer.desktop. Keep ~/.local/share/win2-7-personalizer while its wallpapers are active.
If you tested the earlier experimental panel textures, use Undo before applying another change to restore the previous panel properties. Updating the manager alone will not reset a previously selected background. Old texture files are retained locally so a previously selected image does not disappear unexpectedly.
Requires Python 3.9+, PyGObject GTK3 and xfconf-query. Visual validation in a real XFCE session is still required.

## Aerobird profiles

The repository now includes 36 additional Aerobird folders contributed by the maintainer (18 regular variants and their HDPI counterparts). The personalizer installer imports bundled themes automatically, skipping installed directories. Existing themes and the XFCE panel layout are not overwritten. These additional themes contain GTK3 and XFWM4 resources; do not assume they include native GTK2/GTK4 variants. For other trusted, extracted upstream archives, use:

```bash
bash import-aerobird.sh /path/to/extracted-aerobird
```

The importer skips already installed themes, including our existing Aerobird and Aerobird-Blue. Reopen the manager to discover new variants. The actual bundled names Blush, Chocolate, Frost, Fuchsia, Lavendar, Leaf, Lime, Pumpkin, Ruby, Sea, Sky, Slate, Sun, Taupe, Twilight, Violet, Vista and XP-Royale (including -hdpi) are recognized. Pairings use the closest existing menu colors; they are approximate. Select an Aerobird profile to preselect GTK, matching XFWM (if present), and suggested Angujanú/Kesú assets by color or Vista/XP family. Missing assets stay unchanged. Unrecognized colors remain selectable without automatic menu matching. You may override every suggestion before clicking Apply. Profiles never change XFCE panel layout, background settings, Docklike configuration, sound or icons. The pairings are suggestions, not verified pixel-perfect matches. Install Angujanú normally to obtain its Vista, XP, SilverXP and XP button resources.

## Graphical setup assistant

Run `bash GUIInstall.sh` from the repository, as the desktop user. The GTK3 assistant launches the unchanged `install.sh`, `uninstall.sh` or optional `install-personalizer.sh` in a real terminal. This preserves interactive questions, sudo prompts, progress, offline behavior and exit status. A terminal remains open until Enter is pressed. The existing scripts can still be used directly. The initial installer supports the same two initial themes and three icon themes as before; the optional manager provides the expanded catalog afterwards. The original uninstaller does not remove additional imported themes or manager files. Undo experimental changes separately first. The assistant now reuses the historical installer artwork as an Aero-style header and footer, with a welcome page and Back/Next/Close navigation. Spanish is selected automatically for Spanish desktop locales; English otherwise. The installation scripts still run in a terminal; navigation does not start or cancel them. No changes to stable panel XML or Docklike config.

The four GIF assets in `Files/setup-art` are recovered unchanged from `Files/pics` in historical commit 40c9ea85ecaab54ec8fa8d258d69186e63a75988. The original background is used as a header crop; the original footer and navigation arrows are retained. Redistribution rights for historical artwork still need review. No historical fonts or obsolete dependencies are installed.

### Compact classic setup appearance

Inspired by the Seven Transformation Pack screenshot supplied by the maintainer: a compact Aero header with gold title, clear content area, mutually exclusive installation modes as radio buttons, and a neutral bottom navigation bar. The original artwork and navigation arrows remain in the repository; the historic dark footer is retained as an asset but no longer used as the default footer. The setup mode flags remain unchanged. Independent component installation checkboxes are not exposed until supported by the shell installer; existing personalization controls remain independent. Closing the assistant does not terminate a running installer terminal.
