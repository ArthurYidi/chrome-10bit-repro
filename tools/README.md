# Generate test clips and check screenshots

Run the commands from the repository root. Clip generation requires FFmpeg with 10-bit libx265 support. The screenshot checker requires Python 3 and ImageMagick 7.

## Regenerate the comparison videos

Run `sh tools/generate.sh` to recreate `10.mp4` and `8.mp4` for both demos.

## Check a player's gray levels

1. Load `tools/verify-10bit.mp4` in the player. A moving tick below the four gray bands shows that the clip is playing.
2. Hide the controls. Keep the whole player visible, including both white bars the checker uses to locate the bands.
3. On macOS, take a window screenshot and save it as `screenshot.png` at its original size. Browser automation can change how Chrome composites video.
4. Run `python3 tools/verify.py --check screenshot.png`.

The checker exits with status `0` if all four bands pass. It returns a nonzero status if a band fails or it can't locate the pattern.

## How the checker scores each band

The checker averages each RGB channel on a scale of 0 to 255. The highest and lowest channel averages must differ by at most 0.5. The mean brightness must fall within 0.6 of the target to allow for rounding to the nearest integer.

These tolerances assume an SDR screenshot with the sRGB transfer function. The four bands use limited-range 10-bit luma values of 116, 126, 152 and 504. Both chroma channels stay at 512.

## Regenerate the calibration video

Run `python3 tools/verify.py --generate` to recreate the two-second loop. It uses HEVC Main 10 Level 4.1 and Display P3 at 804 × 1748 pixels and 60&nbsp;fps.
