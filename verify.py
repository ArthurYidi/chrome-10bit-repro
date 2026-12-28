"""Generate the HEVC test pattern or check one native screenshot."""
import argparse
import re
import subprocess
import sys
from array import array
from pathlib import Path
from statistics import mean

WIDTH, HEIGHT = 804, 1748
LEVELS = (116, 126, 152, 504)  # Limited-range 10-bit luma
BAR_WIDTH = 600
TOP, BOTTOM = 224, 1424  # Centers of the two white registration bars
VIDEO = Path(__file__).with_name("verify-10bit.mp4")


def samples(value, count):
    data = array("H", [value]) * count
    if sys.byteorder != "little":
        data.byteswap()
    return data.tobytes()


def generate():
    black = samples(64, WIDTH)
    bar = samples(64, 102) + samples(940, BAR_WIDTH) + samples(64, 102)
    luma = bytearray(black * HEIGHT)
    for index, level in enumerate(LEVELS):
        start = TOP + index * 300
        luma[start * WIDTH * 2:(start + 300) * WIDTH * 2] = samples(level, WIDTH * 300)
    for center in (TOP, BOTTOM):
        luma[(center - 16) * WIDTH * 2:(center + 16) * WIDTH * 2] = bar * 32
    chroma = samples(512, WIDTH * HEIGHT // 2)
    command = [
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p10le",
        "-s", f"{WIDTH}x{HEIGHT}", "-r", "60", "-i", "-",
        "-vf", "setparams=range=limited:colorspace=bt709:color_primaries=smpte432:color_trc=iec61966-2-1",
        "-c:v", "libx265",
        "-preset", "fast", "-crf", "10", "-x265-params", "level-idc=4.1:log-level=error",
        "-tag:v", "hvc1", "-color_range", "tv", "-colorspace", "bt709",
        "-color_primaries", "smpte432", "-color_trc", "iec61966-2-1",
        "-movflags", "+faststart", str(VIDEO),
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        for frame in range(120):
            # A moving tick makes it easy to distinguish playback from a still.
            row = bytearray(black)
            x = 102 + 4 * frame
            row[x * 2:(x + 120) * 2] = samples(700, 120)
            luma[1500 * WIDTH * 2:1524 * WIDTH * 2] = row * 24
            encoder.stdin.write(luma)
            encoder.stdin.write(chroma)
    if encoder.returncode:
        raise SystemExit(encoder.returncode)


def locate(rows):
    # Find long near-white runs with a matching bar two widths below.
    white = re.compile(rb"[\xe6-\xff]{80,}")
    for y, row in enumerate(rows):
        for run in white.finditer(row[::3]):
            width = run.end() - run.start()
            lower = y + round(width * (BOTTOM - TOP + 16) / BAR_WIDTH)
            if lower >= len(rows):
                continue
            if any(abs(match.start() - run.start()) <= 3 and
                   abs(match.end() - run.end()) <= 3
                   for match in white.finditer(rows[lower][::3])):
                return run.start(), y + round(width * 16 / BAR_WIDTH), width
    raise SystemExit("No matching bars found. Capture the entire visible player at native size.")


def check(path):
    ppm = subprocess.check_output(["magick", str(path), "-alpha", "off", "-depth", "8", "ppm:-"])
    header, dimensions, maximum, pixels = ppm.split(b"\n", 3)
    if header != b"P6" or maximum != b"255":
        raise SystemExit("Expected an 8-bit RGB screenshot.")
    stride = int(dimensions.split()[0]) * 3
    rows = [pixels[i:i + stride] for i in range(0, len(pixels), stride)]
    left, top, width = locate(rows)
    failed = False
    for index, level in enumerate(LEVELS):
        center = top + round(width * (index + 0.5) / 2)
        radius = width // 12
        patch = b"".join(row[width + left * 3:2 * width + left * 3]
                         for row in rows[center - radius:center + radius])
        rgb = [mean(patch[channel::3]) for channel in range(3)]
        target = (level - 64) * 255 / 876
        spread = max(rgb) - min(rgb)
        error = mean(rgb) - target
        passed = spread <= 0.5 and abs(error) <= 0.6
        failed |= not passed
        print(f"{'PASS' if passed else 'FAIL'}  target {target:6.2f}  "
              f"RGB {rgb[0]:6.2f} {rgb[1]:6.2f} {rgb[2]:6.2f}  "
              f"spread {spread:.2f}  brightness error {error:+.2f}")
    return int(failed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--generate", action="store_true")
    source.add_argument("--check", type=Path, metavar="SCREENSHOT")
    args = parser.parse_args()
    if args.generate:
        generate()
    else:
        sys.exit(check(args.check))
