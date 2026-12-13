# Developing CaptureKit

The app runs with the Python standard library. The integration test also needs FFmpeg and FFprobe on PATH, Playwright for Python, and its Chromium build.

```sh
python -m pip install playwright
python -m playwright install chromium
python test_recorder.py
```

The test starts an ephemeral loopback server. Chromium receives a simulated screen, a changing color pattern as its webcam, and synthetic audio. It records at 1080p, moves the camera circle, pauses, resumes and downloads the file into a temporary directory. FFprobe checks dimensions and audio/video frames. FFmpeg decodes early and late frames to check that the camera content moved between corners.

To regenerate the README image, run `python test_recorder.py --preview docs/recorder.png`. Inspect the picture for personal details before committing. The simulated device name is replaced for the screenshot.

For capture or permission changes, also try a real window, a portrait source, denied permissions and stopping through the browser's sharing control. Check that camera and mic indicators turn off and that the downloaded clip plays. Shared audio requires a supported source. Keep personal recordings, logs and machine-specific paths out of pull requests.

## Source map

- `launch.py` serves the single page on loopback and opens the browser.
- `index.html` contains the UI, canvas draw loop, stream setup, audio mixer and recording lifecycle.
- `Start CaptureKit.cmd` and `Install CaptureKit Command.cmd` provide Windows shortcuts.
- `test_recorder.py` exercises the capture flow and checks the encoded output.
