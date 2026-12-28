# Chrome on macOS: sticky header blur or rounded corners can tint 10-bit HEVC video

## Steps to reproduce

1. Open `index.html` in desktop Chrome on macOS with HEVC playback support at 100% zoom. Start with both checkboxes cleared.
2. Enable **Blur behind the sticky header**. Compare the middle gray patches in both 10-bit videos with the 8-bit controls. The header uses `backdrop-filter: blur(8px)` and stays above the videos.
3. Disable blur. Enable **Round the second video in each pair**. Only the second video of each pair gets `border-radius: 14.76% / 6.79%`.
4. For measurements, use a native macOS screenshot and average the center of each patch to account for dithering.

## Expected

All patches should stay neutral. Both copies of each video should match.

## Desktop observations

Chrome 159 on macOS 26.6.1 (Apple Silicon), measured in native screenshots.
With square corners, enabling only the header blur changed both 10-bit videos even though the header did not overlap them.

| Middle patch | Blur off | Blur on |
| --- | --- | --- |
| 10-bit HEVC | #1A1A1A (rounded mean) | #181A18 |
| 8-bit HEVC | #1A1A1A | #1A1A1A |

In a separate test with the original 10-bit video, rounding the video itself changed a gray area from RGB (25.64, 25.65, 25.66) to (24, 26, 24). The two controls allow each trigger to be tested independently.

## Headless comparison

Headless Chrome for Testing 159.0.8154.112 on the same Mac showed the green shift in **both** 10-bit videos in the earlier corners-only test. Use desktop Chrome to investigate the effect of toggling the radius.

| Headless Chrome | Left | Middle | Right |
| --- | --- | --- | --- |
| 10-bit, square and rounded | #0E0F0E | #181A18 | #7E807E |
| 8-bit, square and rounded | #0F0F0F | #1A1A1A | #808080 |

[Headless Chrome screenshot](chrome159.png)

## Test inputs

The page uses native video elements with no JavaScript or filters. The two comparison clips contain 24 identical 600 × 160 frames encoded with lossless x265, limited-range 4:2:0, BT.709 matrix, Display P3 primaries and sRGB transfer.

FFmpeg decoding verified every sample in every frame. The 8-bit luma values are 29, 38 and 126 with Cb = Cr = 128. The 10-bit values are exactly four times those values (116, 152, 504 with Cb = Cr = 512).

To regenerate the clips, run `sh generate.sh` with FFmpeg and 8/10-bit libx265 support. Tested with FFmpeg 8.1.2.

## Automated screenshot verification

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
