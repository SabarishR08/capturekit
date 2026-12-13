# CaptureKit

I built CaptureKit to record a quick walkthrough, narrate it and save the video straight to my laptop. A small Python launcher opens the recorder in your browser. The screen, camera and audio stay on your machine.

[Download the latest release](https://github.com/SabarishR08/capturekit/releases/latest) | [Recording guide](docs/recording.md) | [Development and testing](CONTRIBUTING.md) | [MIT license](LICENSE)

![CaptureKit recording a simulated desktop with the camera bubble at the bottom right and microphone enabled](docs/recorder.png)

## Record your first clip

Use Python 3.10+ and desktop Chrome or Edge. The launcher uses only the Python standard library.

**Windows** | Extract the release ZIP and double-click **Start CaptureKit.cmd**. Keep the terminal open during recording.

**From a terminal** | Run these commands with Python on your PATH.

```sh
git clone https://github.com/SabarishR08/capturekit.git
cd capturekit
python launch.py
```

1. Click **Choose screen** and pick a tab, window or display. For shared sound, enable **Shared audio** before opening the picker and select audio there if available.
2. Turn on **Camera bubble** or **Microphone** as needed. Drag the circle in the preview to keep it clear of your work. You can move it during recording.
3. Choose 720p, 1080p or 1440p, then press **Record**. Pause and resume as needed.
4. Press **Stop**, check the preview and click **Save video**. Confirm the download before closing the tab. Press Ctrl+C in the terminal to stop the launcher.

**For short recordings.** CaptureKit buffers the recording in the browser until you save it. Available memory limits long sessions. Reloading the page can lose unsaved work. The browser chooses MP4 or WebM based on supported codecs. Shared audio varies by operating system and selected source.

## How capture works

```mermaid
flowchart LR
    L[Python loopback server] -->|Serves UI| UI[Recorder tab]
    UI -->|Browser picker| S[Screen or tab]
    UI -->|Permission| C[Camera]
    UI -->|Permission| M[Microphone]
    S -->|Video| V[Canvas compositor]
    C -->|Circular crop| V
    S -->|Shared audio| A[Web Audio mixer]
    M --> A
    V -->|Video track| R[MediaRecorder]
    A -->|Optional audio track| R
    R --> B[Buffered chunks]
    B --> P[Preview]
    P --> D[Local download]
```

The browser draws the camera into the same canvas as the screen. Its position and size become part of the exported video. The Python server listens on a random port on 127.0.0.1 and serves a single page. CaptureKit has no upload service or account requirement.

## Optional Windows shortcut

Run **Install CaptureKit Command.cmd** once. It creates `%USERPROFILE%\bin\capturekit.cmd` and leaves any conflicting command intact. If prompted, add `%USERPROFILE%\bin` to your user PATH and reopen the terminal. Run `capturekit` from any directory. Keep the checkout in its original location because the shortcut points to it.

For a browser you choose yourself, run `python launch.py --no-browser` and open the printed URL.

## Verification

The [integration test](test_recorder.py) records simulated sources in Chromium, downloads the video and inspects the decoded frames. It checks that the camera moves from one corner to the other and that the file contains audio. See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and manual device checks.
