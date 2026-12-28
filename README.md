# Header blur, elliptical corners or SVG clipping give 10-bit HEVC video a green tint in Chrome on macOS

## Steps to reproduce

1. Open one of the demos below in desktop Chrome on a Mac with HEVC support.
2. Compare the middle gray patches where the videos meet. The top video is 10-bit HEVC. The bottom video is an 8-bit control.
3. Check and uncheck the box while watching the top patch.

Each demo changes one CSS property.

- [Header blur](https://arthuryidi.github.io/chrome-10bit-repro/) applies `backdrop-filter: blur(8px)` to a sticky header. Stay at the top of the page so the header stays clear of the videos.
- [Elliptical corners](https://arthuryidi.github.io/chrome-10bit-repro/corners.html) applies `border-radius: 16px / 15px` to both videos.
- [SVG clipping](https://arthuryidi.github.io/chrome-10bit-repro/clip.html) applies `clip-path: url(#rounded)` to both videos. The SVG contains one rounded rectangle.

## Expected result

The middle patches should match and stay neutral gray in both states.

## Actual result

Each CSS change gives the 10-bit patch a slight green tint. Clearing the checkbox restores neutral gray. The 8-bit patch stays gray throughout.

| Middle patch | Checkbox off | Checkbox on |
| --- | --- | --- |
| 10-bit HEVC | `#1A1A1A` | `#181A18` |
| 8-bit HEVC | `#1A1A1A` | `#1A1A1A` |

These values are rounded RGB averages from native macOS screenshots.

In the corners demo, `border-radius: 16px` makes each corner circular. The 10-bit patch stayed gray. With `border-radius: 16px / 15px`, each corner has a horizontal radius of 16 px and a vertical radius of 15 px. The 10-bit patch turned slightly green.

## Test environment

- Google Chrome 159.0.8154.113 (stable)
- macOS 26.6.1 on Apple M2 Pro
- ANGLE Metal renderer, 2× display scale

Safari 26.6 on the same Mac kept both middle patches at `#1A1A1A` (rounded mean) with each of the three effects on and off. Chromium and Chrome Canary remain untested.

## Test files

All three pages use [10.mp4](10.mp4) and [8.mp4](8.mp4). Each clip contains 24 identical frames with neutral chroma. Each 10-bit limited-range YCbCr sample is four times the corresponding 8-bit value.

[Generate the clips or check a calibration screenshot](tools/README.md)
