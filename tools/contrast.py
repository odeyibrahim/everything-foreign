#!/usr/bin/env python3
"""WCAG contrast check for the palette used in site/styles.css. Run: python3 tools/contrast.py  (all text pairs should be >= 4.5)"""
def lum(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def cr(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + .05) / (lb + .05)
BG, WHITE, SEC, INK, DARK = "#F8F5F1", "#FFFFFF", "#EDE7DF", "#251E1A", "#251E1A"
pairs = [("body text on paper", "#3C302A", BG), ("body text on white", "#3C302A", WHITE), ("headings on paper", INK, BG),
 ("muted text on paper", "#6B5E50", BG), ("muted text on white", "#6B5E50", WHITE), ("muted text on tag/pill", "#3C302A", SEC),
 ("link / italic accent on paper", "#2F63D1", BG), ("link on white", "#2F63D1", WHITE), ("kicker on white", "#2F63D1", WHITE),
 ("primary button label", "#FFFFFF", "#2F63D1"), ("primary button hover", "#FFFFFF", "#1f4fb5"), ("WhatsApp button", "#FFFFFF", "#1b6e3a"),
 ("ghost button label on paper", INK, BG), ("error text on white", "#b3261e", WHITE), ("error text on pink field", "#b3261e", "#fff6f5"),
 ("dark band body text", "#d9d0c4", DARK), ("dark band headings", "#FFFFFF", DARK), ("dark band accent (kicker, em)", "#8fb0f8", DARK),
 ("dark card note", "#b9ad9e", DARK), ("footer text", "#d9d0c4", DARK), ("step number on dark", "#FFFFFF", "#3a332f")]
bad = 0
for n, f, b in pairs:
    r = cr(f, b); bad += r < 4.5; print(f"{'PASS' if r >= 4.5 else 'FAIL'}  {r:5.2f}:1  {n}")
raise SystemExit(1 if bad else 0)
