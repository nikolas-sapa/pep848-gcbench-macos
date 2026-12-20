# Preregistered threshold control for gcbench runs (EXP-003 and LEG700 baseline).
# Reads GC_T0/GC_T1/GC_T2 from the environment; does nothing when unset.
import gc as _gc
import os as _os
_t0 = _os.environ.get("GC_T0"); _t1 = _os.environ.get("GC_T1"); _t2 = _os.environ.get("GC_T2")
if _t0 or _t1 or _t2:
    _cur = _gc.get_threshold()
    _gc.set_threshold(int(_t0) if _t0 else _cur[0],
                      int(_t1) if _t1 else _cur[1],
                      int(_t2) if _t2 else _cur[2])
