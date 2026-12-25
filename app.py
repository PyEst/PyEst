import importlib.util
import os
import sys

_src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "source")

sys.path.insert(0, _src)

_spec = importlib.util.spec_from_file_location("_pyest_app", os.path.join(_src, "app.py"))
_mod = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_mod)
main = _mod.main

if __name__ == "__main__":
    raise SystemExit(main())
