# Midnight Purple: a qBittorrent theme

A dark, minimal UI theme for qBittorrent 5.x, made to match a KDE Plasma desktop
using the Breeze Black color scheme with a purple accent.

- Near-black backgrounds with a purple accent
- Square rows with thin dividers and a muted selection
- Flat sidebar with an accent bar on the selected filter
- Underlined tabs, small corner radii, thin scrollbars
- Status colors: green downloading, purple seeding, amber stalled, blue checking, red errors

Best with **Preferences → Behavior → Use icons from system theme** (e.g. Papirus Dark)
and the toolbar set to **Icons Only**.

## Install

1. Put this folder somewhere permanent, e.g. `~/.local/share/qbittorrent-themes/midnight-purple`.
2. In qBittorrent: **Tools → Preferences → Behavior → Use custom UI Theme**.
3. Pick `config.json` from this folder using its **full path** (qBittorrent does not expand `~`).
4. Restart qBittorrent (File → Exit, then open it again).

## Files

- `config.json`: palette and torrent state colors
- `stylesheet.qss`: the Qt stylesheet
