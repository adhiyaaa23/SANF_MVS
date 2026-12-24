#!/usr/bin/env python3
"""
Root entrypoint for Streamlit Community Cloud & local quickstart:
    streamlit run streamlit_app.py
"""

import importlib.util
import pathlib
import sys

APP_PATH = pathlib.Path(__file__).resolve().parent / "09_Working_PoC_Prototype" / "app_rmis_poc.py"
if str(APP_PATH.parent) not in sys.path:
    sys.path.insert(0, str(APP_PATH.parent))

spec = importlib.util.spec_from_file_location("app_rmis_poc", str(APP_PATH))
assert spec is not None and spec.loader is not None
app_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app_mod)

if __name__ == "__main__":
    app_mod.main()
else:
    app_mod.main()
