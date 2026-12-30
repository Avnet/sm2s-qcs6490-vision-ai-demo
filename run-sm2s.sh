#!/bin/sh
# Starts the Vision AI demo (github.com/Avnet/QCS6490-Vision-AI-Demo, MIT) on the SM2S-QCS6490
# Ubuntu or Debian example image with kernel 6.6. Run it as the desktop user, from the demo folder.
# Needs: the second GStreamer with Qualcomm's plugins in /opt/qcom/gst (starter qcom-gst), the
# Qualcomm AI Runtime libraries in /opt/qcom/qnn/lib, models in /etc/models, labels in /etc/labels.
cd "$(dirname "$0")" || exit 1
export XDG_RUNTIME_DIR=${XDG_RUNTIME_DIR:-/run/user/$(id -u)}
export WAYLAND_DISPLAY=${WAYLAND_DISPLAY:-wayland-0}
export GDK_BACKEND=wayland
export LD_LIBRARY_PATH=/opt/qcom/qnn/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}
export ADSP_LIBRARY_PATH="/opt/qcom/qnn/lib/rfsa/adsp;/usr/lib/dsp/cdsp"
export GST_DEBUG="qtiml*:1" QNN_LOG_LEVEL=0 ADSP_LOG_LEVEL=1
exec qcom-gst python3 visionai.py "$@"
