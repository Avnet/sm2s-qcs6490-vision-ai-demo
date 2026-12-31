#!/bin/sh
# Prepares the Vision AI demo on the SM2S-QCS6490 Ubuntu or Debian example image (kernel 6.6 or 6.18).
# Needs internet. Needs no administrator rights: everything goes into this folder and into
# ~/.local/share/qcom-qnn. It prints every step. Run it again at any time, finished steps are skipped.
set -e
cd "$(dirname "$0")"
D=$(pwd)/data
QNN=${XDG_DATA_HOME:-$HOME/.local/share}/qcom-qnn/lib
command -v qcom-gst >/dev/null || { echo "This image has no qcom-gst. The demo needs the example image with kernel 6.6 (revision l or later) or with kernel 6.18 (revision h or later)." >&2; exit 1; }
mkdir -p "$D/models" "$D/labels"

get() {  # get <url> <file>
    [ -s "$2" ] && { echo "have   $2"; return 0; }
    echo "fetch  $1"
    curl -fL --retry 3 -s -o "$2.part" "$1"
    mv "$2.part" "$2"
}

L=https://raw.githubusercontent.com/quic/sample-apps-for-qualcomm-linux/refs/heads/main/artifacts/json_labels
for n in hrnet_pose classification deeplabv3_resnet50 yolox monodepth hrnet_settings; do
    get "$L/$n.json" "$D/labels/$n.json"
done
H=https://huggingface.co/qualcomm
get "$H/Inception-v3/resolve/60c6a08f58919a0dc7e005ec02bdc058abb1181b/Inception-v3_w8a8.tflite" "$D/models/inception_v3_quantized.tflite"
get "$H/DeepLabV3-Plus-MobileNet/resolve/fa276f89cce8ed000143d40e8887decbbea57012/DeepLabV3-Plus-MobileNet_w8a8.tflite" "$D/models/deeplabv3_plus_mobilenet_quantized.tflite"
get "$H/HRNetPose/resolve/dbfe1866bd2dbfb9eecb32e54b8fcdc23d77098b/HRNetPose_w8a8.tflite" "$D/models/hrnet_pose_quantized.tflite"
get "$H/Midas-V2/resolve/13de42934d09fe7cda62d7841a218cbb323e7f7e/Midas-V2_w8a8.tflite" "$D/models/midas_quantized.tflite"
get "$H/Yolo-X/resolve/2885648dda847885e6fd936324856b519d239ee1/Yolo-X_w8a8.tflite" "$D/models/yolox_quantized.tflite"

if [ -s "$QNN/libQnnTFLiteDelegate.so" ]; then
    echo "have   Qualcomm AI Runtime libraries in $QNN"
else
    echo "fetch  Qualcomm AI Runtime libraries from Qualcomm's download server into $QNN"
    echo "       They are under Qualcomm's licence. The licence file is saved next to them."
    python3 fetch_qnn.py "$QNN.part"
    rm -rf "$QNN"
    mv "$QNN.part" "$QNN"
fi
echo "Done. Start the demo with ./run.sh"
