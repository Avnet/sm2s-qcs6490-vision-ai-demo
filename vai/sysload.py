"""Load figures for the "System Utilization" chart, read from the kernel.

Stands in for vai/qprofile.py on an image without Qualcomm's profiler `qprof`:
the processor's load comes from /proc/stat, the memory in use from
/proc/meminfo and the graphics processor's load from the kgsl driver. The
kernel offers no figure for the NPU, so that one stays None and the window
shows "n/a".
"""
import threading
import time

from vai.common import HW_SAMPLING_PERIOD_ms

GPU_BUSY = "/sys/class/kgsl/kgsl-3d0/gpu_busy_percentage"


def _cpu_times():
    """(busy, total) ticks of all cores since the start of the system."""
    with open("/proc/stat") as f:
        fields = [int(v) for v in f.readline().split()[1:]]
    idle = fields[3] + (fields[4] if len(fields) > 4 else 0)     # idle and waiting for storage
    total = sum(fields[:8])                                      # guest time is already in user time
    return total - idle, total


def _memory_pct():
    values = {}
    with open("/proc/meminfo") as f:
        for line in f:
            name, _, rest = line.partition(":")
            if name in ("MemTotal", "MemAvailable"):
                values[name] = int(rest.split()[0])
    return 100.0 * (values["MemTotal"] - values["MemAvailable"]) / values["MemTotal"]


def _gpu_pct():
    with open(GPU_BUSY) as f:
        return float(f.read().split()[0])


class SysLoadProcess(threading.Thread):
    """Same calls as QProfProcess, so the window does not care which one it has."""

    def __init__(self):
        self.enabled = True
        self.CPU = 0.0
        self.GPU = 0.0
        self.MEM = 0.0
        threading.Thread.__init__(self)

    def run(self):
        try:
            busy_before, total_before = _cpu_times()
        except (OSError, ValueError, IndexError):
            busy_before = total_before = 0
        while self.enabled:
            time.sleep(HW_SAMPLING_PERIOD_ms / 1000)
            try:
                busy, total = _cpu_times()
                if total > total_before:
                    self.CPU = 100.0 * (busy - busy_before) / (total - total_before)
                busy_before, total_before = busy, total
            except (OSError, ValueError, IndexError):
                pass
            try:
                self.MEM = _memory_pct()
            except (OSError, ValueError, KeyError, ZeroDivisionError):
                pass
            try:
                self.GPU = _gpu_pct()
            except (OSError, ValueError, IndexError):
                pass

    def Close(self):
        self.enabled = False

    def get_cpu_usage_pct(self):
        return round(self.CPU, 2)

    def get_gpu_usage_pct(self):
        return round(self.GPU, 2)

    def get_memory_usage_pct(self):
        return round(self.MEM, 2)

    def get_dsp_usage_pct(self):
        return None
