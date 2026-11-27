import ast
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
out=Path("render-output");out.mkdir(exist_ok=True)
preview=Path("docs/generated");preview.mkdir(parents=True,exist_ok=True)
tree=ast.parse(Path("encode.py").read_text())
fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=="encode")
env={}
exec(compile(ast.Module(body=[fn],type_ignores=[]),"encode.py","exec"),env)
img=np.zeros((256,320,3),np.uint8)
frames=[]
for n in range(96):
    im=Image.new("L",(64,40))
    d=ImageDraw.Draw(im)
    x=n%48
    d.ellipse((x,8,x+13,21),fill=255)
    d.rectangle((45-x//2,26,55-x//2,31),fill=255)
    env["encode"](img,np.asarray(im),n)
    frames.append(im.resize((320,200),Image.Resampling.NEAREST))
encoded=Image.fromarray(img[:,:,::-1])
encoded.save(out/"encoded.png")
frames[0].save(out/"input.gif",save_all=True,append_images=frames[1:],duration=100,loop=0)
(preview/"input.gif").write_bytes((out/"input.gif").read_bytes())
encoded.resize((640,512),Image.Resampling.NEAREST).save(preview/"preview.webp",quality=90)

# Modulate the original 320x256 packed image, not the enlarged preview.
from pysstv.color import ScottieDX
from scipy.io import wavfile
from scipy.signal import spectrogram
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

wav_path = out / "scottie-dx.wav"
ScottieDX(encoded.convert("RGB"), 16000, 16).write_wav(str(wav_path))
rate, samples = wavfile.read(wav_path)
assert rate == 16000 and samples.ndim == 1
assert 260 < len(samples) / rate < 280, "Unexpected Scottie DX duration"

# Compute the spectrogram from the actual generated PCM, not pixel values.
freq, times, power = spectrogram(
    samples.astype(np.float32) / 32768.0,
    fs=rate, window="hann", nperseg=512, noverlap=384,
    scaling="spectrum", mode="psd",
)
band = (freq >= 800) & (freq <= 2600)
freq, power = freq[band], power[band]
reference = max(float(power.max()), 1e-12)

def db(p):
    return 10 * np.log10(np.maximum(p / reference, 1e-10))

fig, axes = plt.subplots(2, 1, figsize=(12, 6.4), layout="constrained")
# Mean-pool power in time for the overview to keep the preview lightweight.
block = max(1, int(np.ceil(len(times) / 1800)))
count = len(times) // block
pooled = power[:, :count * block].reshape(len(freq), count, block).mean(axis=2)
end = times[count * block - 1] + (times[1] - times[0]) / 2
overview = axes[0].imshow(
    db(pooled), origin="lower", aspect="auto", cmap="magma",
    extent=(0, end, freq[0], freq[-1]), vmin=-50, vmax=0,
    interpolation="nearest",
)
axes[0].set_title("Full Scottie DX transmission")
detail = times <= 8
axes[1].pcolormesh(times[detail], freq, db(power[:, detail]),
                   shading="auto", cmap="magma", vmin=-50, vmax=0)
axes[1].set_title("First 8 seconds: VIS header and RGB scan tones")
for ax in axes:
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Frequency (Hz)")
    ax.set_yticks([1200, 1500, 1900, 2300])
    ax.set_ylim(900, 2500)
fig.colorbar(overview, ax=axes, label="Relative power (dB)")
fig.savefig(out / "spectrogram.png", dpi=120)
plt.close(fig)
with Image.open(out / "spectrogram.png") as plot:
    plot.convert("RGB").save(preview / "spectrogram.webp", quality=90)
