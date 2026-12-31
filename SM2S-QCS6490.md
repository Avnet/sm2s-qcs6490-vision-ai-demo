# This copy: Vision AI demo for the SM2S-QCS6490 Ubuntu and Debian example images

This repository is an adaptation of [Avnet/QCS6490-Vision-AI-Demo](https://github.com/Avnet/QCS6490-Vision-AI-Demo)
(MIT licence, see `LICENSE`) for the Ubuntu 24.04 and Debian 13 example images of the SM2S-QCS6490 module
with kernel 6.6 or 6.18. It is an example that is still in development.

## State

- The program starts on the Ubuntu image with `run.sh` and finds a USB camera by itself.
- The five model pipelines (pose, classification, object detection, depth, segmentation) run on the NPU.
- Changed against the original: header picture for the SM2S-QCS6490, the information pages about the
  VisionAI-Kit are removed, model folders are variables, a fallback for the Python binding on Debian 13.
- Under kernel 6.18 the plugins draw with Mesa. The program sees that by itself and converts the
  frames of a USB camera on the processor. The models run on the NPU as under kernel 6.6.
- Not adapted yet: the load graphs need Qualcomm's profiler and stay empty, the exit is slow.

## What it needs on the board

The example image with kernel 6.6 (revision l or later) or with kernel 6.18 (revision h or later). It carries the second GStreamer with Qualcomm's
plugins (starter `qcom-gst`) and the Python packages.

## Install and start

```
./install.sh
./run.sh
```

`install.sh` needs internet and no administrator rights. It fetches the labels and the five models
into `data/`, and the Qualcomm AI Runtime libraries for the NPU from Qualcomm's download server into
`~/.local/share/qcom-qnn/lib`. Those libraries are under Qualcomm's licence.

Do not use `launch_visionai_with_env.sh` or `exit.sh` of the original on these images: the first one
redirects the system logs, the second one shuts the board down.
