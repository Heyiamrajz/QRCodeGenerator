const input = document.querySelector('#payload');
const canvas = document.querySelector('#code');
const status = document.querySelector('#status');
const download = document.querySelector('#download');

document.querySelector('#sample').addEventListener('click', () => {
  input.value = 'https://example.com';
  input.form.requestSubmit();
});
input.form.addEventListener('submit', event => {
  event.preventDefault();
  try {
    const value = input.value.trim();
    if (!value) throw new Error('Enter some text or a link.');
    qrcode.stringToBytes = qrcode.stringToBytesFuncs['UTF-8'];
    const code = qrcode(0, 'M');
    code.addData(value);
    code.make();
    const count = code.getModuleCount();
    const margin = 4;
    const scale = Math.max(3, Math.floor(440 / (count + margin * 2)));
    canvas.width = canvas.height = (count + margin * 2) * scale;
    const draw = canvas.getContext('2d');
    draw.fillStyle = '#fff';
    draw.fillRect(0, 0, canvas.width, canvas.height);
    draw.fillStyle = '#000';
    for (let row = 0; row < count; row++) {
      for (let col = 0; col < count; col++) {
        if (code.isDark(row, col)) draw.fillRect((col + margin) * scale, (row + margin) * scale, scale, scale);
      }
    }
    download.href = canvas.toDataURL('image/png');
    download.hidden = canvas.hidden = false;
    status.textContent = 'Your QR code is ready.';
    status.dataset.error = 'false';
  } catch (error) {
    download.hidden = canvas.hidden = true;
    status.textContent = error instanceof Error ? error.message : 'This text is too long for one QR code.';
    status.dataset.error = 'true';
  }
});
