# Chrome on macOS renders neutral HEVC Main 10 grays with a green tint

## Steps to reproduce

1. On a machine with HEVC Main and Main 10 playback support, run `python3 -m http.server 8000 --bind 127.0.0.1` from this directory.
2. Open http://127.0.0.1:8000/ in Chrome at 100% zoom. Both video elements display a static first frame.
3. Capture a PNG screenshot and sample the center of each patch. At device scale factor 1, use x = 124, 324, 524 and y = 144 (8-bit) or 344 (10-bit).

## Expected

Both rows should show neutral grays with equal R, G and B values.

## Observed

Chrome for Testing 159.0.8154.112, headless, macOS 26.6.1 on Apple Silicon, 648 × 448 CSS pixels, device scale factor 1. The green channel is 1–2 levels higher in the 10-bit row.

| HEVC profile | Left | Middle | Right |
| --- | --- | --- | --- |
| Main (8-bit) | #0F0F0F | #1A1A1A | #808080 |
| Main 10 (10-bit) | #0E0F0E | #181A18 | #7E807E |

![Chrome screenshot showing three gray patches at each bit depth](chrome159.png)

## Test inputs

The page uses native video elements with no JavaScript or filters. Both included clips contain 24 identical 600 × 160 frames encoded with lossless x265, limited-range 4:2:0, BT.709 matrix, Display P3 primaries and sRGB transfer.

FFmpeg decoding verified every sample in every frame. The 8-bit luma values are 29, 38 and 126 with Cb = Cr = 128. The 10-bit values are exactly four times those values (116, 152, 504 with Cb = Cr = 512).

To regenerate the clips, run `sh generate.sh` with FFmpeg and 8/10-bit libx265 support. Tested with FFmpeg 8.1.2.
