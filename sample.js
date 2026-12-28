const button = document.querySelector('button');
const output = document.querySelector('output');

// Locate the right-hand gray column in the captured display. Its width is
// 1/3 of a video and its height spans two stacked 600 × 160 videos.
function findPair(data, width, height) {
  function isGray(offset) {
    return data[offset] >= 120 && data[offset] <= 135 &&
      data[offset + 1] >= 120 && data[offset + 1] <= 135 &&
      data[offset + 2] >= 120 && data[offset + 2] <= 135;
  }

  const matches = [];
  for (let y = 0; y < height; y += 4) {
    let start = 0;
    for (let x = 0; x <= width; x++) {
      if (x < width && isGray(4 * (y * width + x))) continue;
      const size = x - start;
      if (size >= 60 && start >= 2 * size && y + 1.55 * size < height) {
        const center = Math.floor(start + size / 2);
        const grayAt = row => isGray(4 * (row * width + center));
        if (!grayAt(y - 4)) {
          // Rounded corners shorten the first scanline. Infer the full
          // column width from its uninterrupted vertical center instead.
          let bottom = y;
          while (bottom < height && grayAt(bottom)) bottom++;
          const column = (bottom - y) / 1.6;
          if (size >= column * 0.55 && size <= column * 1.08 && start >= 2 * column - 4) {
            matches.push({ x: Math.round(start - column / 2), y, size: column });
          }
        }
      }
      start = x + 1;
    }
  }
  if (matches.length !== 1) {
    throw new Error('Keep one complete comparison visible and try again.');
  }
  return matches[0];
}

function measure(image, width, height) {
  const canvas = document.createElement('canvas');
  canvas.width = width;
  canvas.height = height;
  const context = canvas.getContext('2d');
  context.drawImage(image, 0, 0);
  const { data } = context.getImageData(0, 0, width, height);
  const pair = findPair(data, width, height);
  const radius = Math.floor(pair.size / 8);

  return ['10-bit', '8-bit'].map((label, row) => {
    const cy = pair.y + Math.round((0.4 + row * 0.8) * pair.size);
    const sum = [0, 0, 0];
    for (let y = cy - radius; y < cy + radius; y++) {
      for (let x = pair.x - radius; x < pair.x + radius; x++) {
        const offset = 4 * (y * width + x);
        for (let c = 0; c < 3; c++) sum[c] += data[offset + c];
      }
    }
    const rgb = sum.map(value => value / (4 * radius * radius));
    if (rgb.some(value => value < 18 || value > 34)) {
      throw new Error('Could not verify the middle patches. Keep both rows visible.');
    }
    const hex = rgb.map(value => Math.round(value).toString(16).padStart(2, '0')).join('');
    return label + '   #' + hex.toUpperCase() + '   RGB ' + rgb.map(v => v.toFixed(2)).join(', ');
  }).join('\n');
}

async function capture() {
  let stream;
  button.disabled = true;
  try {
    stream = await navigator.mediaDevices.getDisplayMedia({
      video: { displaySurface: 'monitor' }, audio: false
    });
    const track = stream.getVideoTracks()[0];
    if (track.getSettings().displaySurface !== 'monitor') {
      throw new Error('Choose Entire Screen to include browser compositing.');
    }
    const video = document.createElement('video');
    video.srcObject = stream;
    video.muted = true;
    await video.play();
    // Allow the screen chooser to disappear before reading the frame.
    await new Promise(resolve => setTimeout(resolve, 500));
    output.textContent = measure(video, video.videoWidth, video.videoHeight);
  } catch (error) {
    output.textContent = error.name === 'NotAllowedError' ? 'Capture canceled. You can also paste a screenshot.' : error.message;
  } finally {
    stream?.getTracks().forEach(track => track.stop());
    button.disabled = false;
  }
}

button.disabled = !navigator.mediaDevices?.getDisplayMedia;
button.addEventListener('click', capture);
document.addEventListener('paste', async event => {
  const file = event.clipboardData.files[0];
  if (!file?.type.startsWith('image/')) return;
  try {
    const image = await createImageBitmap(file);
    output.textContent = measure(image, image.width, image.height);
  } catch (error) {
    output.textContent = error.message;
  }
});
