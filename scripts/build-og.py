#!/usr/bin/env python3
"""Render the landing's link-preview card, og.png (1200x630), with headless Chrome, and stamp it (register M-0009).

    python3 scripts/build-og.py

Moved here from demo/build-og.py on 2026-11-26, when the drawings left for demo.thonly.org/book/: the card is the live
site's, so it is drawn from the live site's own covers (scripts/build-site.py), never from a drawing. The card's markup
was checked string-identical to the one demo/build-og.py drew before the move; the PNG was not re-rendered by the move.

The card: the reading room by day, the five drawn covers standing on its sill. No person in it. Chrome needs the network
for the fonts; offline it renders the fallback stack and looks wrong without erroring — check the image before publishing.
⭐ THE GENERATOR STAMPS ITS OWN OUTPUT (/media): a card rebuilt without the stamp is an undeclared file the next commit
would (rightly) refuse. It is drawn from the site's own tokens by headless Chrome: the drawing is code that AI wrote, so its label says `composite`.
"""
import importlib.util, io, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
_spec = importlib.util.spec_from_file_location("site", os.path.join(HERE, "build-site.py"))
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
STAMP = os.path.join(ROOT, "..", "..", "..", ".claude", "skills", "media", "scripts", "stamp.py")

K = S.ROOM
SILL = 556   # the shelf the five books stand on
SCENE = ('<svg class="room" viewBox="0 0 1200 630">' + K.defs("o") + K.R(0, 0, 1200, 630, "var(--wall)")
         + "".join(K.window(x, 26, 176, 330, "o", i) for i, x in enumerate((640, 832, 1024)))
         + K.R(0, SILL, 1200, 74, "var(--d1)") + K.R(0, SILL, 1200, 13, "var(--d3)")
         + "".join(K.shade(222 + i * 189, SILL + 8, 92, 7) for i in range(5))
         + K.pot(72, SILL + 10, 1.7, 1, l=62) + K.lamp(1132, SILL + 10, "o", 1.15) + "</svg>")
LIBRARY_CARD = """<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,600&family=IBM+Plex+Sans:wght@400;600&display=swap">
<style>
  :root{%s}
  *{box-sizing:border-box;margin:0}
  html,body{width:1200px;height:630px;overflow:hidden}
  body{color:#16141c;font-family:"IBM Plex Sans",sans-serif;position:relative;-webkit-font-smoothing:antialiased}
  .room{position:absolute;inset:0;width:1200px;height:630px}
  .lit,.stars{opacity:0}.beam{opacity:.5}
  .t{position:absolute;left:64px;top:44px;width:540px}
  h1{font-family:"Newsreader",Georgia,serif;font-weight:600;font-size:92px;line-height:1;letter-spacing:-.02em;margin-bottom:16px}
  p{font-size:27px;line-height:1.4;color:#3d3850}
  .foot{margin-top:10px;font-weight:600;font-size:24px;color:#5f4596}
  .row{position:absolute;left:138px;top:%dpx;display:flex;gap:17px}
  .bookcover{display:block;width:172px;height:auto;border-radius:5px;box-shadow:0 2px 4px rgba(20,16,30,.25),0 10px 26px rgba(20,16,30,.28)}
</style></head><body>%s
<div class="t"><h1>The Library</h1><p>Five books shaped Thon Ly. Beside each is the book he gives forward.</p><p class="foot">book.thonly.org</p></div>
<div class="row">%s</div>
</body></html>""" % (K.css_vars("day"), SILL - 241 + 4, SCENE, "".join(S.book_cover(el, "en", 172) for el in ("Air", "Earth", "Water", "Fire", "Space")))


def main():
    if not os.path.exists(CHROME):
        sys.exit("Chrome not found at %s" % CHROME)
    out = os.path.join(ROOT, "og.png")
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "card.html")
        io.open(src, "w", encoding="utf-8").write(LIBRARY_CARD)
        subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=1200,630", "--virtual-time-budget=4000", "--screenshot=" + out, "file://" + src],
                       check=True, capture_output=True)
    print("og.png %d bytes" % os.path.getsize(out))
    subprocess.run(["python3", STAMP, out, "--source", "composite", "--rights", "cc0", "--register", "M-0009",
                    "--disclosure", "in this file's own label",
                    "--note", "the library's link-preview card, drawn from the site's own tokens and covers"],
                   check=True, capture_output=True)


if __name__ == "__main__":
    main()
