"""Fusion script: exports the plate drill-template drawings to PDF (one file per plate) in %TEMP%.

The drawings live in the Fusion project folder `Drawings` and are made by hand (Top view, 1:1, A4
landscape, centre marks, hole dimensions, English text); the 100 mm rulers are a sheet sketch "Rulers".
Already open drawings are exported as they are (unsaved edits included); others are opened first.

Run through Fusion MCP: runpy.run_path(path)["run"]("").
Then on Linux:  python3 merge_drawings.py <TEMP> ../../static/files/kpi-rover-drill-templates.pdf
"""
import os

import adsk.core
import adsk.drawing

NAMES = {lvl: f"KPI-Rover-DrillTemplate-{lvl}" for lvl in ("L1", "L2", "L3")}


def run(_context: str):
    app = adsk.core.Application.get()
    active = app.activeDocument
    folder = next(f for f in active.dataFile.parentProject.rootFolder.dataFolders if f.name == "Drawings") \
        if active.dataFile else None
    tmp = os.environ["TEMP"]
    for lvl, name in NAMES.items():
        doc = next((d for d in app.documents if d.name.rsplit(" v", 1)[0] == name), None)
        if doc is None:
            df = next(f for f in folder.dataFiles if f.name == name)
            doc = app.documents.open(df, True)
        dr = adsk.drawing.DrawingDocument.cast(doc).drawing
        out = os.path.join(tmp, f"kpi_dwg_{lvl}.pdf")
        opt = dr.exportManager.createPDFExportOptions(out)
        opt.openPDF = False
        opt.useLineWeights = True
        print(lvl, doc.name, "modified" if doc.isModified else "saved", dr.exportManager.execute(opt))
    active.activate()
