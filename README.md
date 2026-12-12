# CaptureKit

A lightweight, local-first screen recorder with a draggable front-camera bubble. Built for fast, private recordings with zero cloud uploads, no accounts, and no duration limits.

## Features

- **Screen, Window & Tab Capture** — Record your full screen, a specific application window, or a browser tab.
- **Draggable Camera Bubble** — Overlay a circular webcam feed with adjustable size and mirror mode, positioned anywhere on the canvas.
- **Audio Mixing** — Capture microphone and system audio together.
- **Quality Presets** — Choose between 720p, 1080p, and 1440p output.
- **Pause, Resume & Preview** — Pause mid-recording, resume seamlessly, and preview before saving locally.
- **100% Local & Private** — Runs on a lightweight local Python HTTP server; recordings stay in your browser memory until you save them directly to disk.

## Architecture

```mermaid
flowchart TD
    U[User] --> UI[Browser Recorder UI]
    UI --> SC[Screen Capture API]
    UI --> WC[Webcam & Mic Stream]
    SC --> C[HTML5 Canvas Compositor]
    WC --> C
    C --> MR[MediaRecorder Engine]
    MR --> B[Local Video Blob]
    B --> P[In-Browser Preview & Download]
    L[launch.py Local Server] --> UI
```

## Quick Start

### Prerequisites
- **Python 3.10+**
- **Google Chrome** or **Microsoft Edge**

### Clone
```bash
git clone https://github.com/SabarishR08/capturekit.git
cd capturekit
```

### Run

**Option 1 — Double-click launcher (Windows):**
Double-click `Start CaptureKit.cmd` to start the local server and open CaptureKit in your default browser.

**Option 2 — Python CLI:**
```bash
python launch.py
```

## Global `capturekit` Command Alias (Windows)

Register `capturekit` as a global command so you can launch it from **any** Command Prompt or PowerShell window:

1. Double-click **`Install CaptureKit Command.cmd`** (or run it from terminal).
   - This creates `%USERPROFILE%\bin\capturekit.cmd` pointing to your cloned `launch.py`.
2. Make sure `%USERPROFILE%\bin` is in your Windows `PATH`:
   - Open **Start** → search **"Edit environment variables for your account"**
   - Select **`Path`** → **Edit** → **New** → add `%USERPROFILE%\bin` → **OK**
3. Open a new CMD or PowerShell window anywhere and run:
   ```cmd
   capturekit
   ```
   Press `Ctrl+C` in the terminal when you're done to stop the local server.

### Easy Access Tips
- **Desktop Shortcut:** Right-click `Start CaptureKit.cmd` → **Send to** → **Desktop (create shortcut)**.
- **Win+R Run Dialog:** Once `%USERPROFILE%\bin` is on your `PATH`, press `Win+R`, type `capturekit`, and hit **Enter**.

## Project Structure

```text
capturekit/
├── index.html                      # Self-contained recorder UI & canvas compositor
├── launch.py                       # Local HTTP server & browser launcher
├── Start CaptureKit.cmd            # Windows double-click launcher
├── Install CaptureKit Command.cmd  # Registers global `capturekit` CLI command
├── test_recorder.py                # Automated Playwright verification test
├── LICENSE                         # MIT License
└── README.md
```

## Testing

Start the local server (`python launch.py`), then run the automated Playwright verification suite against its URL:

```bash
python test_recorder.py http://127.0.0.1:<port>/
```

## License

[MIT](LICENSE)
