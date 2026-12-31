#!/bin/sh
# Starts the Vision AI demo on the SM2S-QCS6490 Ubuntu or Debian example image (kernel 6.6 or 6.18).
# Run it as the desktop user. Run install.sh once before the first start.
cd "$(dirname "$0")" || exit 1
D=$(pwd)/data
[ -s "$D/models/yolox_quantized.tflite" ] || { echo "Run ./install.sh first." >&2; exit 1; }
export VAI_MODELS=$D/models VAI_LABELS=$D/labels
export XDG_RUNTIME_DIR=${XDG_RUNTIME_DIR:-/run/user/$(id -u)}
export WAYLAND_DISPLAY=${WAYLAND_DISPLAY:-wayland-0}
export GDK_BACKEND=wayland
export GST_DEBUG="qtiml*:1" QNN_LOG_LEVEL=0 ADSP_LOG_LEVEL=1
exec qcom-gst python3 visionai.py "$@"
