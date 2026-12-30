# This copy: Vision AI demo for the SM2S-QCS6490 Ubuntu and Debian example images

This repository is an adaptation of [Avnet/QCS6490-Vision-AI-Demo](https://github.com/Avnet/QCS6490-Vision-AI-Demo)
(MIT licence, see `LICENSE`) for the Ubuntu 24.04 and Debian 13 example images of the SM2S-QCS6490 module
with kernel 6.6. It is an example that is still in development.

## State

- The program starts on the Ubuntu image with `run-sm2s.sh` and finds a USB camera by itself.
- The five model pipelines (pose, classification, object detection, depth, segmentation) run on the NPU.
- Not adapted yet: the header picture and the information pages still describe the VisionAI-Kit, the
  load graphs need Qualcomm's profiler, the exit is slow, there is no install script.

## What it needs on the board

- The second GStreamer with Qualcomm's plugins in `/opt/qcom/gst` and the starter `qcom-gst`.
- The Qualcomm AI Runtime libraries in `/opt/qcom/qnn/lib`.
- Packages `python3-numpy python3-gi-cairo gir1.2-gtk-3.0`.
- Models in `/etc/models` and labels in `/etc/labels`, fetched as `install.sh` of the original does.

## Start

```
./run-sm2s.sh
```

Do not use `launch_visionai_with_env.sh` or `exit.sh` of the original on these images: the first one
redirects the system logs, the second one shuts the board down.
