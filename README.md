# OmniStream Pro for Windows

[Download the latest Windows ZIP](https://github.com/Xmon4u/OmniStream-Pro-v2/releases/latest). Extract the full folder and run `OmniStreamPro.exe`. Keep `bin` and `_internal` beside it. The 2.6.1 package contains the Python desktop client. The [native C++ build](https://github.com/Xmon4u/OmniStream-Pro-v2/releases/tag/v2.6.0) is available separately.

OmniStream Pro is a Windows video downloader for authorized HLS (M3U8), DASH (MPD) and direct media files. Queue links from your browser and combine multiple audio tracks in MKV with FFmpeg.

In the Python desktop client, direct downloads use a temporary file in the destination folder. Cancelling a transfer or receiving fewer bytes than the server advertised leaves the previous file intact.

<div align="center">

![OmniStream Pro Banner](desktop/app_icon.png)

### Universal Multi-Audio HLS/M3U8 Stream Downloader & Browser Bridge

**High-performance stream download suite with concurrent multi-file downloads, browser extension integration, and real-time progress tracking.**

[![Release](https://img.shields.io/github/v/release/Xmon4u/OmniStream-Pro-v2?style=for-the-badge&logo=github)](https://github.com/Xmon4u/OmniStream-Pro-v2/releases/latest)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-06b6d4?style=for-the-badge&logo=windows)](https://github.com/Xmon4u/OmniStream-Pro-v2)
[![Extension](https://img.shields.io/badge/Chrome%20Extension-Manifest%20V3%20v2.6.0-10b981?style=for-the-badge&logo=googlechrome)](extension)
[![License](https://img.shields.io/badge/License-MIT-f59e0b?style=for-the-badge)](LICENSE)

</div>

---

## Overview

**OmniStream Pro** is an all-in-one media downloading suite combining a Windows desktop application and a Chrome/Edge browser extension.

Capture adaptive HLS/M3U8 and DASH video streams, automatically preserve all available multi-language audio tracks, and multiplex them into a single `.mkv` container with no quality loss. Download multiple files simultaneously, each with its own real-time progress bar, speed indicator, and individual cancel button.

---

## Key Features

### Desktop Application

- **Auto Download Mode & Strict Sequential Engine**: Automatically enforces 1-by-1 sequential FIFO processing for auto batches, resolving each stream just-in-time before download begins.
- **Lazy Stream Resolution**: Eliminates remote stream token expiration (HTTP 401/403) by dynamically obtaining fresh stream tokens right before downloading.
- **Excel (.xlsx / .csv) Import & Export**: Dedicated `📥 Import Excel` and `📊 Export Excel` queue toolbar buttons powered by `openpyxl`.
- **8 Synchronized Download Modes**: `Normal`, `Netflix Mode`, `Title Only`, `IMDb Mode`, `TMDB Mode`, `Title + ID`, `Sub Merge`, and `Auto Mode`.
- **Live Download Progress & Speed**: Real-time download percentage completed (`XX.X% done`), speed indicator in MB/s or KB/s, estimated time remaining (ETA), and smooth Chrome-style progress bar animation.
- **Concurrent Multi-File Downloads**: Download multiple files simultaneously — each with its own engine, progress bar, speed indicator, and **Cancel** button.
- **Individual Cancel per Item**: Cancel any specific download without stopping others.
- **Inline Title Edit / Rename**: Edit titles directly from the software upon download completion — click the pencil icon in the queue to rename both the card and the file on disk instantly.
- **Control Panel Integration & Native Uninstaller**: Full Windows Control Panel ("Programs and Features") and Settings ("Installed Apps") registration with a dedicated native uninstaller (`uninstall.exe`) and Start Menu shortcut for clean removal.
- **Auto-Cleanup**: Automatically deletes temporary cache and intermediate segment files (`.m4a`, `.aac`, `.ts`, `.mp4` chunks) after multiplexing, preserving disk space and keeping only the clean final video.
- **Batch Queue**: Links sent from the extension or pasted manually queue up automatically. Click **Download All** to process the entire queue.
- **Multi-Audio MKV Muxing**: Downloads and muxes every audio track into a single container with proper language track metadata.
- **16x Parallel Segment Downloads**: Concurrent segment downloads via N_m3u8DL-RE for maximum speed.
- **Dual-Mode Engine**: Supports both adaptive playlists (`.m3u8`, `.mpd`) and direct video files (`.mp4`, `.mkv`, `.webm`, `.mp3`).
- **cURL Importer**: Paste any `cURL (bash)` or `cURL (cmd)` command from browser DevTools; headers, cookies, referers, and tokens are parsed automatically.
- **Auto-Dependency Management**: Automatically downloads `N_m3u8DL-RE` and `ffmpeg` if they are missing.
- **Live Terminal**: Real-time logging console with progress bar, completion status, and log export.
- **Safe Abort**: Stop any ongoing download cleanly at any point.

### Browser Extension (Chrome / Edge / Chromium)

- **Smart Movie Scanner**: In-DOM active-tab movie page scanner (`chrome.scripting.executeScript`) for DooPlay, WordPress, PsyPlay, and modern streaming layouts with title, poster, quality, and year extraction without CORS or Cloudflare blocks.
- **1-Click MS Excel (.xlsx) Export**: Bundled SheetJS (`xlsx.mini.min.js`) for native client-side spreadsheet generation.
- **Send to OmniStream Pro**: Instant bridge transmission to the desktop queue.
- **One-Click Copy Button**: Each detected stream card includes a **Copy** button alongside **Download** to copy the direct URL instantly with toast confirmation.
- **God Mode scan & Anti-DevTools**: Deep player probe and F12 / DevTools unlock on protected sites.
- **Multi-format sniffer**: HLS (`.m3u8`), DASH (`.mpd`), MP4, MKV, WebM.
- **Desktop bridge**: localhost transfer on `127.0.0.1:28795` with automatic token security.
- **Header preservation**: Referer, Origin, User-Agent, and related request metadata when available.

---

## System Architecture

```mermaid
graph LR
    subgraph Browser ["Web Browser (Chrome / Edge)"]
        WebPage["Web Page & Media Player"]
        GodMode["God Mode Sniffer & Anti-DevTools"]
        AutoScan["Smart Movie Scanner & Excel Export"]
        ExtSW["Extension Service Worker"]
        Popup["Extension UI (Streams, Auto & Queue)"]
        WebPage --> GodMode
        WebPage --> AutoScan
        GodMode --> ExtSW
        AutoScan --> ExtSW
        ExtSW --> Popup
    end

    subgraph Bridge ["Local Bridge (127.0.0.1:28795)"]
        BridgeServer["HTTP Bridge Server (/add, /auto_download_batch)"]
    end

    subgraph DesktopApp ["OmniStream Pro Desktop"]
        GUI["CustomTkinter Dark GUI"]
        QueueMgr["Queue Manager (Sequential & Batch)"]
        Resolver["Lazy Stream Resolver (Just-In-Time)"]
        Engine["High-Speed Engine (N_m3u8DL-RE + FFmpeg)"]
        OutputMKV["Multi-Audio Lossless MKV File"]
        GUI --> QueueMgr
        QueueMgr --> Resolver
        Resolver --> Engine
        Engine --> OutputMKV
    end

    Popup -- "Auto Batch / Single Stream" --> BridgeServer
    BridgeServer --> GUI
```

---

## Getting Started

### 1. Desktop Application

#### Windows ZIP

1. Download the [latest Windows ZIP](https://github.com/Xmon4u/OmniStream-Pro-v2/releases/latest) and extract it.
2. Open the extracted folder and launch `OmniStreamPro.exe`. Leave the other files in place.

#### Native C++ version

The [2.6.0 release](https://github.com/Xmon4u/OmniStream-Pro-v2/releases/tag/v2.6.0) includes the C++ portable archive and the Windows installer.

#### Run from source
```bash
git clone https://github.com/Xmon4u/OmniStream-Pro-v2.git
cd OmniStream-Pro-v2

pip install -r requirements.txt
cd desktop
python main_gui.py
```

Or simply double-click `Start_OmniStream_Pro.bat` in the root folder.

Verify before publishing:

```bash
cd desktop
python selftest.py
```

---

### 2. Browser Extension

1. Open Google Chrome, Edge, or Brave.
2. Go to `chrome://extensions/` (or `edge://extensions/`).
3. Enable **Developer mode** in the top-right corner.
4. Click **Load unpacked** and select the `extension` folder inside this repository.

---

## How to Download Streams

1. Open the **OmniStream Pro** desktop application.
2. In the browser, open a video page and press play.
3. Click the **OmniStream** extension icon.
4. If the list is empty, click **God Mode scan**.
5. Click **Download** on a detected stream (it appears in the desktop queue).
6. In OmniStream Pro, click **Download All** / start the queue.

OmniStream Pro downloads segments and available audio tracks, then muxes them into an `.mkv` when multi-audio is present.

---

## Building Standalone Executable (.exe)

```bash
cd desktop
python build_exe.py
```

The compiled binary will be placed at `desktop/dist/OmniStream_Pro.exe`.

---

## Project Structure

```
OmniStream_Pro_v2/
â”œâ”€â”€ desktop/
â”‚   â”œâ”€â”€ main_gui.py              # CustomTkinter desktop application
â”‚   â”œâ”€â”€ core_engine.py           # Multi-audio download manager & FFmpeg muxer
â”‚   â”œâ”€â”€ bridge_server.py         # Localhost browser bridge (127.0.0.1:28795)
â”‚   â”œâ”€â”€ extension_manager.py     # Extension deploy / Chrome profile install
â”‚   â”œâ”€â”€ window_chrome.py         # Borderless rounded window chrome
â”‚   â”œâ”€â”€ ui_icons.py              # Line icons + app logo helpers
â”‚   â”œâ”€â”€ setup_dependencies.py    # Auto-downloader for N_m3u8DL-RE and FFmpeg
â”‚   â”œâ”€â”€ build_exe.py             # PyInstaller one-file builder
â”‚   â”œâ”€â”€ selftest.py              # Offline publish checks
â”‚   â”œâ”€â”€ bin/README.md            # Binary tools (auto-downloaded; not in git)
â”‚   â”œâ”€â”€ app_icon.ico
â”‚   â””â”€â”€ app_icon.png
â”‚
â”œâ”€â”€ extension/
â”‚   â”œâ”€â”€ manifest.json            # Chrome MV3 manifest (v2.5.0)
â”‚   â”œâ”€â”€ background.js            # Network sniffer & bridge
â”‚   â”œâ”€â”€ content.js               # Content script injector
â”‚   â”œâ”€â”€ godmode.js               # Deep scan + anti-devtools
â”‚   â”œâ”€â”€ popup.html / .css / .js  # Minimal popup UI
â”‚   â””â”€â”€ icons/
â”‚
â”œâ”€â”€ requirements.txt             # Python dependencies
â”œâ”€â”€ Start_OmniStream_Pro.bat
â”œâ”€â”€ build_release.py             # Builds exe, installer, extension zip
â”œâ”€â”€ LICENSE
â”œâ”€â”€ RELEASE_NOTES.md
â””â”€â”€ README.md
```

---

## Author

**XMON4U** â€” [GitHub: @Xmon4u](https://github.com/Xmon4u)

---

## License

This project is licensed under the MIT License â€” see the [LICENSE](LICENSE) file for details.

