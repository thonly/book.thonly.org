#!/usr/bin/env python3
"""The library's icons: THonly's logo (founder 2026-12-22: "update thonly.com, book.thonly.org"; the ring and light of 2026-10-15 before it).

    python3 scripts/build-icons.py      # writes icon.svg · apple-touch-icon.png · favicon.ico at the site root

Made by MA's shared tools, .claude/lib/logos/icons.py and app-icon.py, from brand.333.eco/logos, and stamped as it writes them (register M-0074).
"""
import os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB, ENV = os.path.join(ROOT, "..", "..", "..", ".claude", "lib", "logos"), {**os.environ, "HOST": "https://book.thonly.org/"}
subprocess.run([sys.executable, os.path.join(LIB, "icons.py"), "thonly", ROOT, "icon.svg=svg", "favicon.ico=ico"], check=True, env=ENV)
subprocess.run([sys.executable, os.path.join(LIB, "app-icon.py"), "thonly", ROOT], check=True, env=ENV)   # the home-screen picture: brand.333.eco/logos/social (/build Default 38)
