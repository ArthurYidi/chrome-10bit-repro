# Chrome on macOS: border-radius changes neutral grays in 10-bit HEVC video

## Steps to reproduce

1. Open `index.html` in desktop Chrome on macOS with HEVC playback support at 100% zoom.
2. Compare the middle gray patches in the 10-bit pair. Both videos use `10.mp4`. The second has `border-radius: 14.76% / 6.79%`.
3. Clear and recheck the checkbox. Watch for a green tint in the second video when the corners are rounded. Repeat with the 8-bit control pair.
4. For a numerical comparison, take a macOS screenshot. Average a small area at the center of each video to account for dithering.

## Expected

Rounding the corners should leave interior colors unchanged. All three patches should remain neutral gray.

## Desktop observation

In Chrome on macOS 26.6.1 (Apple Silicon), the original 10-bit video showed an average RGB of (25.64, 25.65, 25.66) with square corners and (24, 26, 24) with rounded corners in the same flat gray area. The page here uses synthetic patches to isolate that CSS change. The desktop result for this reduced case still needs confirmation.

## Headless comparison

Headless Chrome for Testing 159.0.8154.112 on the same Mac showed the green shift in **both** 10-bit rows. Use desktop Chrome to investigate the effect of toggling the radius.

| Headless Chrome | Left | Middle | Right |
| --- | --- | --- | --- |
| 10-bit, square and rounded | #0E0F0E | #181A18 | #7E807E |
| 8-bit, square and rounded | #0F0F0F | #1A1A1A | #808080 |

[Headless Chrome screenshot](chrome159.png)

## Test inputs

The page uses native video elements with no JavaScript or filters. Both included clips contain 24 identical 600 × 160 frames encoded with lossless x265, limited-range 4:2:0, BT.709 matrix, Display P3 primaries and sRGB transfer.

FFmpeg decoding verified every sample in every frame. The 8-bit luma values are 29, 38 and 126 with Cb = Cr = 128. The 10-bit values are exactly four times those values (116, 152, 504 with Cb = Cr = 512).

To regenerate the clips, run `sh generate.sh` with FFmpeg and 8/10-bit libx265 support. Tested with FFmpeg 8.1.2.
