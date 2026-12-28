// Sample the displayed pixel. Drawing the video to canvas skips page compositing.
const button = document.querySelector('button');
const result = document.querySelector('output');

if (!window.EyeDropper) {
  button.disabled = true;
  result.textContent = 'Open in desktop Chrome on localhost or from a local file.';
}

button.addEventListener('click', async () => {
  try {
    const { sRGBHex } = await new EyeDropper().open();
    const rgb = sRGBHex.slice(1).match(/../g).map(hex => parseInt(hex, 16));
    result.textContent = sRGBHex.toUpperCase() + ' · RGB ' + rgb.join(', ');
  } catch (error) {
    if (error.name !== 'AbortError') result.textContent = error.message;
  }
});
