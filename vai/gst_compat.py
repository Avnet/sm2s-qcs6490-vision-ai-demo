"""Lets the demo run with a GStreamer that is older than the Python binding of the distribution.

The demo runs with the GStreamer in /opt/qcom/gst (starter qcom-gst). On Debian 13 the helper
module of python3-gst-1.0 needs a newer GStreamer and fails to load. The demo uses plain
introspection only, so in that case the helper is left out.
"""
import importlib
import importlib.machinery
import importlib.util
import sys


def apply():
    import gi.overrides
    try:
        importlib.import_module("gi.overrides._gi_gst")
        return False
    except ImportError:
        pass
    for name in ("Gst", "GstVideo", "GstAudio", "GstPbutils", "GstAnalytics"):
        spec = importlib.machinery.ModuleSpec("gi.overrides." + name, None)
        stub = importlib.util.module_from_spec(spec)
        stub.__all__ = []
        sys.modules["gi.overrides." + name] = stub
    return True


apply()
