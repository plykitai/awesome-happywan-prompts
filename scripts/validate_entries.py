#!/usr/bin/env python3
"""Compatibility entrypoint: run the current complete deterministic gate."""
import subprocess
import sys
from pathlib import Path
raise SystemExit(subprocess.call([sys.executable, str(Path(__file__).with_name('build_readme.py')), '--check']))
