# sstv_video_encoder
Video to a image,convert image to sstv and you'll see the video.视频转图片，在图片转慢扫描电视时你可以看到视频。
It can encode 96 frames which sizes are 64x40.它可以编码96帧，大小64x40。

## Automatic rendering / 自动渲染

[![Render gallery](https://github.com/Kevin0412/sstv_video_encoder/actions/workflows/render-gallery.yml/badge.svg)](https://github.com/Kevin0412/sstv_video_encoder/actions/workflows/render-gallery.yml)

| Input video / 原始输入动画 | Encoded image / SSTV 编码图 |
| :---: | :---: |
| ![Original 96-frame input animation](docs/generated/input.gif) | ![Encoded SSTV image](docs/generated/preview.webp) |

The original `encode()` function packs 96 monochrome 64×40 input frames into a single 320×256 RGB image. The two previews show the same synthetic moving-pattern sequence before and after encoding; the input animation is enlarged for readability.

原始 `encode()` 将 96 帧 64×40 黑白画面编码到一张 320×256 彩色图像中。左侧为放大显示的原始动画，右侧为对应的编码图（使用合成测试画面，不是 Bad Apple 原视频）。

### SSTV audio spectrogram / SSTV 音频频谱

![Scottie DX spectrogram of the actual encoded image](docs/generated/spectrogram.webp)

The encoded image above is converted to a real Scottie DX WAV by [PySSTV](https://github.com/dnet/pySSTV). The spectrogram shows the complete transmission and a close-up of the first 8 seconds, including the VIS header and image scan tones. Download the full WAV from the workflow artifacts to listen or test a receiver.

将上方编码图通过 PySSTV 的 Scottie DX 模式转换为真实音频。频谱展示完整传输与前 8 秒的细节（含 VIS 帧头和图像扫描信号）。完整 WAV 仅保存在 Actions artifacts 中，不提交到 Git。

[Download workflow artifacts](https://github.com/Kevin0412/sstv_video_encoder/actions).

The original video is bad apple.原视频是bad apple。
You can download it from Bilibili.你可以在哔哩哔哩上下载。
https://www.bilibili.com/video/BV1xx411c79H
video.png and video1.png are made by encode.py.You can watch the video in SSTV,mode Scottie DX.video.png和video1.png由encode.py制作。您可以在慢扫描电视中观看视频，模式为Scottie DX。
![64](https://user-images.githubusercontent.com/45508696/171625877-cc3f7d7e-aba3-4ce0-99c6-afe56002ab56.jpg)
