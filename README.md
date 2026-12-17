<div align="center">

# Midnight Purple: a dark qBittorrent theme

**A modern, minimal dark theme for qBittorrent 5 with a purple accent.**
Clean flat sidebar, square rows, subtle selection and thin scrollbars. Tested on Windows and Linux.

[![Download](https://img.shields.io/github/v/release/MrKaito333/qbittorrent-midnight-purple?style=flat-square&label=download&color=7e57c2&labelColor=0d0d0e)](https://github.com/MrKaito333/qbittorrent-midnight-purple/releases/latest)
![qBittorrent 5.x](https://img.shields.io/badge/qBittorrent-5.x-7e57c2?style=flat-square&labelColor=0d0d0e)
![Tested platforms](https://img.shields.io/badge/Windows%20%7C%20Linux-tested-7e57c2?style=flat-square&labelColor=0d0d0e)
![License](https://img.shields.io/github/license/MrKaito333/qbittorrent-midnight-purple?style=flat-square&color=7e57c2&labelColor=0d0d0e)

<img src="assets/screenshot.png" width="900" alt="qBittorrent with the Midnight Purple dark theme: white icons, dark transfer list and purple progress bars" />

</div>

## Features

- **True dark UI**: near-black backgrounds that are easy on the eyes and look great on OLED screens
- **Purple accent** on selection, progress bars, focused inputs and active tabs
- **Professional layout**: square rows with thin dividers, flat sidebar with an accent bar, underlined tabs
- **White monochrome icons** in the toolbar, sidebar and settings
- **Thin, quiet scrollbars** and small corner radii
- **Color-coded torrent states**: green downloading, purple seeding, amber stalled, blue checking, red errors
- Full palette for the log and RSS views, not just the main window
- Pure Qt stylesheet (QSS) + `config.json` colors. Nothing to install besides the theme file.

## Install

### Option 1: one file (recommended)

1. Download **`midnight-purple.qbtheme`** from the [latest release](https://github.com/MrKaito333/qbittorrent-midnight-purple/releases/latest).
2. In qBittorrent open **Tools → Options → Behavior**.
3. Tick **Use custom UI Theme** and select the `.qbtheme` file.
4. Restart qBittorrent.

### Option 2: theme folder (easy to customize)

1. Clone or download this repository:
   ```sh
   git clone https://github.com/MrKaito333/qbittorrent-midnight-purple.git
   ```
2. In **Tools → Options → Behavior → Use custom UI Theme**, pick `config.json` from the folder.
   Use the **full path**: qBittorrent does not expand `~`.
3. Restart qBittorrent.

Edit `stylesheet.qss` or the colors in `config.json`, then restart to see your changes.

## Recommended settings

- Leave **Use icons from system theme** unticked, or your system icons will replace the white ones
- Right-click the toolbar → **Icons Only** for a cleaner toolbar
- On Linux, the **Fusion** or **Breeze** Qt style gives the most consistent result

## Compatibility

| Platform | qBittorrent | What was tested |
|---|---|---|
| Windows 11 | 5.3.1 | v1.0.1 `.qbtheme` |
| Linux (Flatpak, KDE Plasma 6) | 5.3.1 | Theme folder, before the v1.0.1 changes |
| macOS | | Not tested |

The v1.0.1 `.qbtheme` and white icons have not been tried on Linux yet. They should work there and on macOS, and qBittorrent 4.6 should work too, but none of that is confirmed.

## Building the `.qbtheme`

```sh
python build.py
```

This writes `dist/midnight-purple.qbtheme`. It needs only Python 3, no Qt. The file is left uncompressed on purpose: zstd-compressed themes fail to load on some qBittorrent builds, including the Windows one.

## Files

| File | What it does |
|---|---|
| `stylesheet.qss` | Qt stylesheet: layout, spacing, borders, scrollbars, tabs |
| `config.json` | Palette and colors for torrent states, log and RSS |
| `icons/` | White versions of qBittorrent's icons |
| `build.py` | Packs the theme into the `.qbtheme` |
| `midnight-purple.qbtheme` | Everything bundled for one-click install (in Releases) |

## License

[MIT](LICENSE), except the icons in `icons/`, which are recolored from qBittorrent and keep [its license](icons/LICENSE.md) (GPL-3.0-or-later).
