"""Exercise the downloaded recording with simulated screen, webcam and audio."""

import argparse
import json
import subprocess
import tempfile
from contextlib import contextmanager
from http.server import ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

from launch import App


@contextmanager
def serve():
    with ThreadingHTTPServer(("127.0.0.1", 0), App) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/"
        finally:
            server.shutdown()
            thread.join()


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--preview", type=Path, help="Save a screenshot using only simulated sources"
    )
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp, serve() as url, sync_playwright() as pw:
        feed = Path(tmp).resolve() / "test.y4m"
        subprocess.run(
            [
                "ffmpeg",
                "-loglevel",
                "error",
                "-f",
                "lavfi",
                "-i",
                "testsrc2=size=640x480:rate=24",
                "-t",
                "2",
                str(feed),
            ],
            check=True,
        )
        browser = pw.chromium.launch(
            args=[
                "--use-fake-device-for-media-stream",
                "--use-fake-ui-for-media-stream",
                "--use-file-for-fake-video-capture=" + str(feed),
            ]
        )
        context = browser.new_context(
            viewport={"width": 1350, "height": 860}, accept_downloads=True
        )
        page = context.new_page()
        page.set_default_timeout(30000)
        errors = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.on(
            "console",
            lambda msg: (
                print(msg.text[:170], flush=True) if msg.type == "error" else None
            ),
        )
        page.goto(url)
        page.evaluate("""() => {
          navigator.mediaDevices.getDisplayMedia = async () => {
            const c=document.createElement('canvas')
            c.width=1920;c.height=1080
            const g=c.getContext('2d')
            const start=performance.now()
            function paint(){
              g.fillStyle='#15283b';g.fillRect(0,0,c.width,c.height)
              g.fillStyle='#a7f2cb';g.font='bold 68px sans-serif';g.fillText('CaptureKit   /   Recording demo',110,160)
              g.fillStyle='white';g.font='40px sans-serif';g.fillText('Simulated screen, camera and microphone',110,245)
              g.fillStyle='#f3b274';g.beginPath();g.arc(150+((performance.now()-start)*.21)%1600,520,38,0,7);g.fill()
            }
            paint();setInterval(paint,33)
            const stream=c.captureStream(30)
            window.testDisplay=stream
            return stream
          }
        }""")
        for name in ("source", "camera", "mic"):
            page.click("#" + name)
            page.wait_for_selector("#source:enabled")
            assert page.locator("#error").is_hidden(), page.locator(
                "#error"
            ).inner_text()
        assert page.is_checked("#camera") and page.is_checked("#mic")
        page.click("#record")
        page.wait_for_selector("#status.live")
        page.wait_for_timeout(1800)
        if args.preview:
            # Chromium labels the synthetic device with an absolute local file path.
            page.locator("#device option:checked").evaluate(
                "option => option.textContent = 'Simulated camera'"
            )
            page.screenshot(path=args.preview, full_page=True)
        rect = page.locator("canvas").bounding_box()

        def move(x, y):
            page.mouse.move(
                rect["x"] + rect["width"] * x, rect["y"] + rect["height"] * y, steps=8
            )

        move(0.85, 0.8)
        page.mouse.down()
        move(0.15, 0.8)
        page.mouse.up()
        page.wait_for_timeout(1400)
        page.click("#pause")
        page.wait_for_selector('#pause:text("Resume")')
        page.wait_for_timeout(600)
        page.click("#pause")
        other = page.context.new_page()
        other.bring_to_front()
        page.wait_for_timeout(2800)
        page.bring_to_front()
        page.click("#stop")
        page.wait_for_selector("#download")
        assert page.evaluate("testDisplay.getTracks().every(t=>t.readyState==='ended')")
        with page.expect_download() as download:
            page.click("#download")
        file = Path(tmp) / (
            "camera-demo" + Path(download.value.suggested_filename).suffix
        )
        download.value.save_as(file)
        print(
            file, file.stat().st_size, page.locator("#timer").inner_text(), flush=True
        )
        page.click("#again")
        assert page.is_disabled("#record") and not page.is_checked("#camera")
        assert not errors, errors
        browser.close()
        verify(file)


def verify(file):
    info = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-count_frames",
                "-show_entries",
                "stream=width,height,codec_name,codec_type,nb_read_frames",
                "-of",
                "json",
                str(file),
            ]
        )
    )
    print(info, flush=True)
    tracks = {x["codec_type"]: x for x in info["streams"]}
    assert (
        tracks["video"]["height"] == 1080
        and tracks["video"]["width"] == 1920
        and int(tracks["video"]["nb_read_frames"]) > 20
    )
    assert int(tracks["audio"]["nb_read_frames"]) > 0
    frames = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(file),
            "-vf",
            "fps=10,scale=320:180",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    size = 320 * 180 * 3

    def bubble(frame, x):
        return sum(
            1
            for y in range(130, 158)
            for col in range(x - 14, x + 14)
            if max(frame[(320 * y + col) * 3 : (320 * y + col) * 3 + 3]) > 145
        )

    for index in (len(frames) // size // 5, len(frames) // size * 4 // 5):
        frame = frames[index * size : (index + 1) * size]
        left, right = bubble(frame, 48), bubble(frame, 272)
        print("Camera interior pixels", left, right)
        assert (
            right > left + 200
            if index < len(frames) // size // 2
            else left > right + 200
        )
    print("Camera, audio, movement, playback file and shutdown passed")


if __name__ == "__main__":
    run()
