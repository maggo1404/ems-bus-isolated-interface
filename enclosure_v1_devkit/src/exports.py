"""Writes the print set (STL, 3MF) and the CAD files (STEP). Run: cad run src/exports.py"""
from pathlib import Path

from cad import model

from assembly import assembly
from enclosure import LED_WINDOWS, light_pipes_print, lid, lid_print, lid_print_plain, tub

ROOT = Path(__file__).resolve().parent.parent
MESH = {"tolerance": 0.01, "angle": 5}

if __name__ == "__main__":
    model.export(assembly(), ROOT / "STEP/assembly.step")
    model.export(tub(), ROOT / "STEP/tub.step")
    model.export(tub(), ROOT / "STL/tub.stl", ROOT / "3MF/tub.3mf", **MESH)
    model.export(lid(), ROOT / "STEP/lid.step")
    model.export(lid_print(), ROOT / "STL/lid.stl", ROOT / "3MF/lid.3mf", **MESH)
    model.export(lid_print_plain(), ROOT / "STL/lid_plain.stl", ROOT / "3MF/lid_plain.3mf", **MESH)
    if LED_WINDOWS:
        model.export(light_pipes_print(), ROOT / "STEP/light_pipes.step")
        model.export(light_pipes_print(), ROOT / "STL/light_pipes.stl", ROOT / "3MF/light_pipes.3mf", **MESH)
