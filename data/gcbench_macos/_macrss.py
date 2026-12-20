"""macOS RSS shim for the gcbench harness (Linux /proc/self/status is absent on macOS).

Provides the same fields the harness reads from /proc/self/status:
  VmRSS  -> current resident set size in MB (mach task_info MACH_TASK_BASIC_INFO)
  VmHWM  -> peak resident set size in MB (resident_size_max)
Falls back to `ps` if the Mach call fails.
"""
import ctypes
import ctypes.util
import subprocess
import sys

_MB = 1024.0 * 1024.0


class _TimeValue(ctypes.Structure):
    _fields_ = [("seconds", ctypes.c_int), ("microseconds", ctypes.c_int)]


class _MachTaskBasicInfo(ctypes.Structure):
    _fields_ = [
        ("virtual_size", ctypes.c_uint64),
        ("resident_size", ctypes.c_uint64),
        ("resident_size_max", ctypes.c_uint64),
        ("user_time", _TimeValue),
        ("system_time", _TimeValue),
        ("policy", ctypes.c_int),
        ("suspend_count", ctypes.c_int),
    ]


_lib = None
if sys.platform == "darwin":
    try:
        _lib = ctypes.CDLL(ctypes.util.find_library("System") or "/usr/lib/libSystem.B.dylib")
        _lib.mach_task_self.restype = ctypes.c_uint
        _lib.task_info.argtypes = [ctypes.c_uint, ctypes.c_int, ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint)]
        _lib.task_info.restype = ctypes.c_int
    except Exception:
        _lib = None

MACH_TASK_BASIC_INFO = 20


def _mach():
    info = _MachTaskBasicInfo()
    count = ctypes.c_uint(ctypes.sizeof(info))
    kr = _lib.task_info(_lib.mach_task_self(), MACH_TASK_BASIC_INFO, ctypes.byref(info), ctypes.byref(count))
    if kr != 0:
        raise OSError("task_info failed: %d" % kr)
    return info.resident_size / _MB, info.resident_size_max / _MB


def _ps():
    out = subprocess.check_output(["ps", "-o", "rss=", "-p", str(__import__("os").getpid())], text=True)
    cur = float(out.strip()) / 1024.0
    import resource
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / _MB
    return cur, max(cur, peak)


def rss_mb():
    try:
        cur, peak = _mach() if _lib is not None else _ps()
    except Exception:
        cur, peak = _ps()
    return {"VmRSS": cur, "VmHWM": max(peak, cur)}


def rss_kb():
    d = rss_mb()
    return {"VmRSS": d["VmRSS"] * 1024.0, "VmHWM": d["VmHWM"] * 1024.0}


def peak_rss_mb():
    try:
        cur, peak = _mach() if _lib is not None else _ps()
    except Exception:
        cur, peak = _ps()
    return max(peak, cur)
