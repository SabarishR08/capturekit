# CaptureKit

A lightweight, local-first screen recorder with a draggable front-camera bubble. Built for fast, private recordings with zero cloud uploads, no accounts, and no duration limits.

## Features

- **Screen, Window & Tab Capture** — Record your full screen, a specific application window, or a browser tab.
- **Draggable Camera Bubble** — Overlay a circular webcam feed with adjustable size and mirror mode, positioned anywhere on the canvas.
- **Audio Mixing** — Capture microphone and system audio together.
- **Quality Presets** — Choose between 720p, 1080p, and 1440p output.
- **Pause, Resume & Preview** — Pause mid-recording, resume seamlessly, and preview before saving locally.
- **100% Local** — Runs on a lightweight local Python HTTP server; recordings stay on your machine.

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
- Python 3.10+
- Chrome or Microsoft Edge

### Run

**Option 1 — Double-click launcher (Windows):**
Double-click `Start CaptureKit.cmd` to start the local server and open CaptureKit in your browser.

**Option 2 — Python CLI:**
```bash
python launch.py
```

**Option 3 — Global `capturekit` command (Windows):**
Run `Install CaptureKit Command.cmd` once to register `capturekit` in `%USERPROFILE%\bin`, then launch from anywhere:
```cmd
capturekit
```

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

Run the automated verification suite (uses Playwright with simulated media devices):

```bash
python test_recorder.py
```

## License

[MIT](LICENSE)
