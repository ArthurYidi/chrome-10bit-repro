#!/bin/sh
set -eu
cd "$(dirname "$0")/.."

# Three limited-range luma values. Scale all planes by four for Main 10.
for bits in 8 10; do
    format=yuv420p
    scale=1
    if [ "$bits" = 10 ]; then
        format=yuv420p10le
        scale=4
    fi
    ffmpeg -loglevel error -y -f lavfi \
        -i "nullsrc=s=600x160:r=24:d=1,format=$format,geq=lum='$scale*if(lt(X,200),29,if(lt(X,400),38,126))':cb='128*$scale':cr='128*$scale',setparams=range=limited:colorspace=bt709:color_primaries=smpte432:color_trc=iec61966-2-1" \
        -c:v libx265 -x265-params lossless=1:log-level=error -tag:v hvc1 \
        -color_range tv -colorspace bt709 -color_primaries smpte432 \
        -color_trc iec61966-2-1 -movflags +faststart "$bits.mp4"
done
