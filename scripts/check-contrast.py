#!/usr/bin/env python3
"""Check WCAG 2.2 contrast for the clay theme tokens. Exit 1 on any failure."""
import re, sys, pathlib
css = (pathlib.Path(__file__).parent.parent / "src/themes/theme-clay.css").read_text()
tok = dict(re.findall(r"--ux4g-color-([a-z]+-\d+):\s*(#[0-9A-Fa-f]{6})", css))
def lum(h):
    c = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + .05) / (lb + .05)
# (foreground, background, minimum, label)
checks = []
for fam in ("primary", "secondary", "tertiary"):
    for step in (600, 700, 800):
        checks.append((tok[f"{fam}-{step}"], tok["neutral-0"], 4.5, f"{fam}-{step} text on neutral-0"))
    checks.append((tok["neutral-50"], tok[f"{fam}-600"], 4.5, f"neutral-50 text on {fam}-600 fill"))
checks += [
    (tok["neutral-900"], tok["neutral-50"], 7, "body text (neutral-900 on neutral-50)"),
    (tok["neutral-700"], tok["neutral-0"], 7, "secondary text (neutral-700 on neutral-0)"),
    (tok["neutral-500"], tok["neutral-0"], 4.5, "tertiary text (neutral-500 on neutral-0)"),
    (tok["neutral-500"], tok["neutral-50"], 4.5, "tertiary text (neutral-500 on neutral-50)"),
    (tok["neutral-900"], tok["tertiary-300"], 7, "ink on yellow fill"),
    (tok["neutral-900"], tok["secondary-300"], 4.5, "ink on orange-300 fill"),
    (tok["primary-600"], tok["neutral-0"], 3, "focus ring primary-600 vs surface (non-text 3:1)"),
]

# Clay surfaces carry a thumbprint grain multiplied over the fill. Measured on the real SVG texture:
# the darkest 1% of pixels are at 83% brightness, the very darkest at 75%. So fills are checked at 78%.
GRAIN = .78
def shade(h, k=GRAIN): return "#%02x%02x%02x" % tuple(int(int(h[i:i+2], 16) * k) for i in (1, 3, 5))
clay = dict(re.findall(r"--clay-([a-z-]+):\s*(#[0-9A-Fa-f]{6})", css))
for fg, fill, label in [("black", "yellow", "ink on yellow"), ("black", "orange", "ink on orange"), ("black", "white", "ink on white clay"),
                        ("black", "sand", "ink on the sand slab"), ("white", "blue", "white on blue"), ("white", "red", "white on red"),
                        ("white", "green", "white on green")]:
    checks.append((clay[fg], shade(clay[fill]), 4.5, f"{label} (fill at grain-darkened {int(GRAIN*100)}%)"))
checks.append((clay["red-deep"], shade(clay["white"]), 4.5, "red-deep text on white clay (error hint)"))
checks.append((tok["neutral-700"], shade(clay["white"]), 4.5, "placeholder (neutral-700) on white clay"))
bad = 0
for fg, bg, mn, label in checks:
    r = ratio(fg, bg); ok = r >= mn; bad += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {r:5.2f}:1 (min {mn})  {label}")
print(f"\n{len(checks) - bad}/{len(checks)} passed")
sys.exit(1 if bad else 0)
