#!/usr/bin/env python3
"""Merges kpi_dwg_L1/L2/L3.pdf (from export_drawings.py) into the downloadable drill-template PDF
and checks that every sheet is A4 landscape with two 100 mm ruler lines (print-scale check).

Run:   python3 merge_drawings.py <dir with kpi_dwg_L*.pdf> ../../static/files/kpi-rover-drill-templates.pdf
Needs: pymupdf.
"""
import os
import sys

import pymupdf

MM = 25.4 / 72


def main():
    src, out = sys.argv[1], sys.argv[2]
    doc = pymupdf.open()
    for lvl in ("L1", "L2", "L3"):
        part = pymupdf.open(os.path.join(src, f"kpi_dwg_{lvl}.pdf"))
        p = part[0]
        w, h = p.rect.width * MM, p.rect.height * MM
        rulers = sum(1 for d in p.get_drawings() for it in d["items"]
                     if it[0] == "l" and abs(abs(it[1].x - it[2].x) + abs(it[1].y - it[2].y) - 100 / MM) < 0.1 / MM)
        print(lvl, f"{w:.1f}x{h:.1f} mm", "rulers", rulers)
        if abs(w - 297) > 0.5 or abs(h - 210) > 0.5 or rulers != 2:
            sys.exit(f"{lvl}: not an A4 landscape sheet with two 100 mm rulers")
        doc.insert_pdf(part)
    doc.set_metadata({"title": "KPI Rover — plywood plate drill templates (1:1)", "author": "KPI Rover"})
    doc.save(out, garbage=4, deflate=True)
    print("written", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
