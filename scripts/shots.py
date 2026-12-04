#!/usr/bin/env python3
"""Regenerate the screenshots, one-pager PDF and deck PDF. Needs Google Chrome and Pillow.
   python3 scripts/shots.py   ->  docs/*.png, pitch/*.png, pitch/one-pager.pdf, pitch/deck.pdf"""
import subprocess, pathlib, shutil, tempfile
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = next(c for c in ("google-chrome", "chromium", "chromium-browser") if shutil.which(c))
SCALE = 1.5
def chrome(*args):
    subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=5000",
                    f"--user-data-dir={tempfile.mkdtemp()}", *args], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
def shot(page, out, w, h):
    chrome(f"--force-device-scale-factor={SCALE}", f"--window-size={w},{h}", f"--screenshot={out}", f"file://{ROOT}/{page}")
def strip(pages, out, h=844, w=390, gap=28, pad=28, bg=(217, 177, 132)):
    ims = []
    for n in pages:
        t = pathlib.Path(tempfile.mkdtemp()) / "s.png"; shot(f"examples/screens/{n}.html", str(t), w, h); ims.append(Image.open(t).convert("RGB"))
    W = sum(i.width for i in ims) + gap * (len(ims) - 1) + pad * 2; H = max(i.height for i in ims) + pad * 2
    c = Image.new("RGB", (W, H), bg); x = pad
    for i in ims: c.paste(i, (x, pad)); x += i.width + gap
    c.save(out, optimize=True)
tmp = pathlib.Path(tempfile.mkdtemp())
strip(["home", "story", "rewards", "parent-gate"], tmp / "screens-mobile.png")
strip(["settings", "consent", "gate-open"], tmp / "screens-grownup.png", h=900)
shot("examples/compare.html", str(tmp / "compare.png"), 1360, 860)
SCALE = 1
shot("examples/index.html", str(tmp / "gallery.png"), 1000, 2600)
SCALE = 1.5
for n in ("screens-mobile", "screens-grownup", "compare"):
    for d in ("docs", "pitch"): shutil.copy(tmp / f"{n}.png", ROOT / d / f"{n}.png")
shutil.copy(tmp / "gallery.png", ROOT / "docs" / "gallery.png")
# PDFs are page screenshots packed as JPEG: the grain texture makes vector PDFs 20 MB. Text is not selectable.
def pages_pdf(src, out, w, h, n, scale):
    global SCALE
    SCALE = scale; big = tmp / "big.png"; shot(src, str(big), w, h * n)
    im = Image.open(big).convert("RGB"); ph = int(h * scale); pw = int(w * scale)
    pages = [im.crop((0, i * ph, pw, (i + 1) * ph)) for i in range(n)]
    pages[0].save(ROOT / out, "PDF", save_all=True, append_images=pages[1:], quality=88, resolution=96 * scale)
pages_pdf("pitch/deck.html", "pitch/deck.pdf", 1280, 720, 9, 1.25)
pages_pdf("pitch/one-pager.html", "pitch/one-pager.pdf", 794, 1123, 1, 2)
print("done")
