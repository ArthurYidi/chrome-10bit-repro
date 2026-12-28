# Header blur or elliptical corners give 10-bit HEVC video a green tint in Chrome on macOS

Open either test in desktop Chrome with HEVC support. Watch the middle gray patches where the two videos meet. Check and uncheck the box.

- [Header blur](https://arthuryidi.github.io/chrome-10bit-repro/) applies `backdrop-filter: blur(8px)` to a sticky header above the videos. The video corners stay square.
- [Elliptical corners](https://arthuryidi.github.io/chrome-10bit-repro/corners.html) applies `border-radius: 16px / 15px` to both videos. This page has no header.

Both patches should stay neutral gray. In Chrome 159 on macOS 26.6.1 (Apple Silicon), either CSS change turned the 10-bit patch slightly green.

## Middle patch colors in macOS screenshots

| Video | Checkbox off | Checkbox on |
| --- | --- | --- |
| 10-bit HEVC | `#1A1A1A` | `#181A18` |
| 8-bit HEVC | `#1A1A1A` | `#1A1A1A` |

With a circular radius of `16px`, the 10-bit patch stayed gray. Reducing only the vertical radius to `15px` reproduced the tint.

## Test clips

Both pages use `10.mp4` and `8.mp4`. Each clip contains 24 identical frames with neutral chroma. Each 10-bit limited-range YCbCr sample is four times the corresponding 8-bit value.

[Generate the clips or check a calibration screenshot](tools/README.md)
