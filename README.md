# 10-bit HEVC video develops a green tint with backdrop-filter or elliptical border-radius on macOS

Open either live demo in desktop Chrome with HEVC support.

- [Header blur](https://arthuryidi.github.io/chrome-10bit-repro/) toggles `backdrop-filter: blur(8px)` on a sticky header above two square videos.
- [Rounded corners](https://arthuryidi.github.io/chrome-10bit-repro/corners.html) toggles `border-radius: 16px / 15px` on both videos. This page has no header.

**Reproduce** — Toggle the single checkbox. Compare the middle patches where the two rows meet.

**Expected** — Both patches stay neutral gray.

**Observed** — Chrome 159 on macOS 26.6.1 (Apple Silicon). Either change alone produced the same shift in native screenshots.

| Middle patch | Off | On |
| --- | --- | --- |
| 10-bit HEVC | #1A1A1A | #181A18 |
| 8-bit HEVC | #1A1A1A | #1A1A1A |

**Circular vs. elliptical corners** — With `border-radius: 16px`, the 10-bit patch stays gray. With `border-radius: 16px / 15px`, it turns slightly green.

The two pages share `10.mp4` and `8.mp4`. Both clips contain 24 identical frames. The 10-bit limited-range YCbCr samples are exactly four times the 8-bit samples, with neutral chroma throughout.

[Optional tools](tools/README.md) cover clip generation and screenshot verification.
