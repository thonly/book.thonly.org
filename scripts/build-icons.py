#!/usr/bin/env python3
"""The library's icons: THonly's logo (founder 2026-12-22: "update thonly.com, book.thonly.org"; the ring and light of 2026-10-15 before it).

    python3 scripts/build-icons.py      # writes icon.svg · apple-touch-icon.png · favicon.ico at the site root

Drawn by MA's shared tool, .claude/lib/logos/icons.py, from brand.333.eco/logos, and stamped as it writes them (register M-0074).
"""
import os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([sys.executable, os.path.join(ROOT, "..", "..", "..", ".claude", "lib", "logos", "icons.py"), "thonly", ROOT,
                "icon.svg=svg", "apple-touch-icon.png=180", "favicon.ico=ico"], check=True, env={**os.environ, "HOST": "https://book.thonly.org/"})
