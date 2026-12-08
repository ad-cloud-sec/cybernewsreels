#!/bin/bash
# One-time setup on a new machine (Claude Code laptop, cloud session, or CI).
set -e
cd "$(dirname "$0")"
pip install --break-system-packages -q pillow numpy scipy soundfile kokoro-onnx onnxruntime faster-whisper playwright 2>/dev/null \
  || pip install -q pillow numpy scipy soundfile kokoro-onnx onnxruntime faster-whisper playwright
mkdir -p tts
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f tts/kokoro-v1.0.onnx ] || curl -sSL -o tts/kokoro-v1.0.onnx $B/kokoro-v1.0.onnx
[ -f tts/voices-v1.0.bin ] || curl -sSL -o tts/voices-v1.0.bin $B/voices-v1.0.bin
command -v ffmpeg >/dev/null || echo "WARNING: install ffmpeg (apt install ffmpeg / brew install ffmpeg)"
# 3D reels only:
if [ "$1" = "3d" ]; then (cd r3d && npm ci && "$(command -v python || command -v python3)" -m playwright install chromium); fi
echo "setup ok"
