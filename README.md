# Header blur or elliptical corners give 10-bit HEVC video a green tint in Chrome on macOS

## Steps to reproduce

1. Open the [header blur demo](https://arthuryidi.github.io/chrome-10bit-repro/) in desktop Chrome on a Mac with HEVC support.
2. Compare the middle gray patches where the two videos meet. The top video is 10-bit HEVC. The bottom video is an 8-bit control.
3. Check the box to apply `backdrop-filter: blur(8px)` to the sticky header. Leave the page at the top so the header stays clear of both videos.
4. Uncheck the box and watch the top patch.

To reproduce the same shift without a header, open the [elliptical corners demo](https://arthuryidi.github.io/chrome-10bit-repro/corners.html). Check and uncheck the box to apply and remove `border-radius: 16px / 15px` on both videos.

## Expected result

The middle patches should match and stay neutral gray in both states.

## Actual result

Either CSS change gives the 10-bit patch a slight green tint. Clearing the checkbox restores neutral gray. The 8-bit patch stays gray throughout.

| Middle patch | Checkbox off | Checkbox on |
| --- | --- | --- |
| 10-bit HEVC | `#1A1A1A` | `#181A18` |
| 8-bit HEVC | `#1A1A1A` | `#1A1A1A` |

These values are rounded RGB averages from native macOS screenshots. With a circular radius of `16px`, the 10-bit patch stayed gray. Reducing only the vertical radius to `15px` reproduced the tint.

## Test environment

- Google Chrome 159.0.8154.113 (stable)
- macOS 26.6.1 on Apple M2 Pro
- ANGLE Metal renderer, 2× display scale

Safari 26.6 kept the patches neutral in an earlier rounded-corner test. The header blur case remains unverified in Safari. The Chrome measurements above are from stable. Chromium and Chrome Canary remain untested.

## Test files

Both pages use [10.mp4](10.mp4) and [8.mp4](8.mp4). Each clip contains 24 identical frames with neutral chroma. Each 10-bit limited-range YCbCr sample is four times the corresponding 8-bit value.

[Generate the clips or check a calibration screenshot](tools/README.md)
