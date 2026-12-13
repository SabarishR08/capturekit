# Recording guide

## Make a short test clip

1. Start the launcher. Keep its terminal and the recorder tab open. Use the printed loopback URL in desktop Chrome or Edge if another browser opens.
2. Turn on **Shared audio** before selecting a source. In the browser picker, choose a tab playing sound and enable the audio checkbox if offered. The recorder reports whether it actually received an audio track.
3. Enable **Microphone** to narrate. Use headphones to reduce feedback.
4. Enable **Camera bubble** and select a camera. Use the size slider, drag the circle away from important text and check whether you want a mirrored image. Mirroring also affects the saved video.
5. Pick a quality preset and press **Record**. Move the bubble while recording, pause briefly and resume. The timer excludes paused time.
6. Press **Stop** or use the browser's stop-sharing control. Preview the file and check the audio. Click **Save video** and confirm the file reached your download folder before closing the tab.

The camera circle appears in the preview and the recorded frames. It does not float over other desktop applications. Switch back to the recorder tab to reposition it.

## Choose a preset

| Preset | Maximum landscape dimensions | Target video rate |
| --- | --- | ---: |
| Compact | 1280 × 720 | 1.3 Mbps |
| Balanced | 1920 × 1080 | 2.6 Mbps |
| Fine detail | 2560 × 1440 | 4.5 Mbps |

The recorder preserves aspect ratio, rounds to even dimensions and avoids enlarging smaller sources. Portrait inputs swap the long and short sides. The canvas requests up to 30 frames per second. When audio is present the requested rate is 96 kbps. The browser decides how closely it can meet those targets.

For code walkthroughs, zoom the editor until small punctuation is legible in the saved clip. Use Compact for slides with large text. Try Fine detail for a high-resolution display with small interface elements.

## Common problems

| Symptom | What to check |
| --- | --- |
| Screen picker unavailable | Open the URL from the running launcher in a desktop browser. A previous session's port may have changed. |
| Repeating preview | Share a different tab or window, or minimize the recorder when sharing the whole display. |
| Missing sound | Check the shared audio indicator. Support varies by browser, operating system and selected source. Release devices and select again to change audio. |
| Camera blocked | Check browser site permissions, the operating system's camera settings and applications already using the camera. |
| Video downloads as WebM | The browser chose a supported WebM encoder. Changing the filename extension cannot convert the media. |
| Sluggish recording | Try a smaller capture area or Compact. Test under the same load as the real session. |

## Where data goes

The Python process binds to 127.0.0.1 on a dynamically assigned port and serves only the recorder page. The page has no upload endpoint, account system or analytics. Browser permissions determine which sources it can read. Everything visible in the shared region, including notifications, can appear in the recording.

MediaRecorder delivers chunks to the page. The page holds them until it can assemble a preview and download. Long takes consume browser resources. A crash or reload before saving can lose the recording. **Release devices** ends a preview without recording. Stop the terminal with Ctrl+C when finished.
