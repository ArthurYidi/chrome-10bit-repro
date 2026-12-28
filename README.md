# Chrome on macOS: 10-bit HEVC grays turn green when CSS changes

Open either page in desktop Chrome with HEVC support. No build or server required.

- [Header blur](index.html) toggles `backdrop-filter: blur(8px)` on a sticky header above two square videos.
- [Rounded corners](corners.html) toggles `border-radius` on both videos. This page has no header.

**Reproduce** — Toggle the single checkbox. Compare the middle patches where the two rows meet.

**Expected** — Both patches stay neutral gray.

**Observed** — Chrome 159 on macOS 26.6.1 (Apple Silicon). Either change alone produced the same shift in native screenshots.

| Middle patch | Off | On |
| --- | --- | --- |
| 10-bit HEVC | #1A1A1A | #181A18 |
| 8-bit HEVC | #1A1A1A | #1A1A1A |

**Measure both rows** — Keep one comparison fully visible. Click **Measure both rows** and choose **Entire Screen**, or paste a native screenshot directly into the page. The script locates the two middle patches and reports averaged RGB and hex values. Capture stops after one measurement. Processing stays in the tab.

A screen capture can itself change the compositing path. Use a pasted macOS screenshot to cross-check unexpected results. On macOS, Control–Shift–Command–4 lets you copy a region containing both videos. Press Command–V in the page.

The two pages share `10.mp4`, `8.mp4` and the optional measurement script `sample.js`. Both clips contain 24 identical frames. The 10-bit limited-range YCbCr samples are exactly four times the 8-bit samples, with neutral chroma throughout. Regenerate with `sh generate.sh` using FFmpeg with libx265.

<details>
<summary>Separate calibration clip and automated screenshot check</summary>

Use `verify-10bit.mp4` as the source in the player under test. This two-second
loop matches the Pay clip (804 × 1748, 60 fps, HEVC Main 10 level 4.1, Display P3).
Two white bars locate four gray bands. A moving tick below the bands indicates playback.

Capture one fully visible player in a native, unscaled PNG with controls hidden.
On macOS, use a window screenshot. Browser automation screenshots may use a
different compositing path. Run with Python 3 and ImageMagick 7:

```sh
python3 verify.py --check screenshot.png
```

Exit 0 means all bands passed. A missing pattern or a failed band returns a
nonzero exit status. The checker compares averaged RGB channels on a 0–255 scale.
The maximum channel spread is 0.5 and the absolute brightness tolerance is 0.6,
allowing rounding to the nearest integer. These thresholds assume an SDR capture
with the sRGB transfer function. The targets use limited-range 10-bit luma codes
116, 126, 152 and 504 with Cb = Cr = 512.

To regenerate this clip separately, run `python3 verify.py --generate` with
FFmpeg and 10-bit libx265 support.

</details>
