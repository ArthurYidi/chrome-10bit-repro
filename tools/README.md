# Optional verification tools

Run these commands from the repository root. To regenerate the two comparison clips,
run `sh tools/generate.sh` with FFmpeg and 10-bit libx265 support.

## Portrait calibration clip

Use `verify-10bit.mp4` as the source in the player under test. This two-second
loop uses the original playback format (804 × 1748, 60 fps, HEVC Main 10 level 4.1, Display P3).
Two white bars locate four gray bands. A moving tick below the bands indicates playback.

Capture one fully visible player in a native, unscaled PNG with controls hidden.
On macOS, use a window screenshot. Browser automation screenshots may use a
different compositing path. Run with Python 3 and ImageMagick 7:

```sh
python3 tools/verify.py --check screenshot.png
```

Exit 0 means all bands passed. A missing pattern or a failed band returns a
nonzero exit status. The checker compares averaged RGB channels on a 0–255 scale.
The maximum channel spread is 0.5 and the absolute brightness tolerance is 0.6,
allowing rounding to the nearest integer. These thresholds assume an SDR capture
with the sRGB transfer function. The targets use limited-range 10-bit luma codes
116, 126, 152 and 504 with Cb = Cr = 512.

To regenerate this clip separately, run `python3 tools/verify.py --generate` with
FFmpeg and 10-bit libx265 support.
