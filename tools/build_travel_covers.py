"""Build the three snap-on travel soles in millimetres (trimesh, shapely, manifold3d, numpy)."""
from pathlib import Path

import manifold3d as mf
import numpy as np
from shapely import Polygon, box, union_all
import trimesh

CASE = Path(__file__).resolve().parents[1] / "002 CASE"
OUTPUT = CASE / "TRAVEL BOTTOM COVERS"
CASES = {
    "RP2040_Zero": "RP2040 ZERO CNC/Endgame_RP2040_Zero_CNC_RevA.stl",
    "NiceNano": "NICE NANO WIRELESS/TheENDGAME2024_NICE_NANO_CASE.stl",
    "NiceNano_Cirque": "NICE NANO CIRQUE/TheENDGAME2024_NICE_NANO_CIRQUE_CASE.stl",
}
# Assembly datum is the underside of the PCB. The finished print is shifted to the bed.
FLOOR = -5.8
BASE = FLOOR - 0.8
SEAT = -1.4
CLIP_Y = 36.0
CLIP_WIDTH = 14.0
SIDE_GAP = 0.50
WALL = 1.20
ROOF_SLOPE = np.tan(np.deg2rad(2))
ROOF_AT_CLIP = 8.6103


def cross_section(points):
    return mf.CrossSection([np.asarray(points)], mf.FillRule.EvenOdd)


def extrude(polygon, bottom, top):
    return cross_section(polygon.exterior.coords).extrude(top - bottom).translate((0, 0, bottom))


def solid_from_mesh(mesh):
    return mf.Manifold(mf.Mesh(np.ascontiguousarray(mesh.vertices, dtype=np.float32),
                               np.ascontiguousarray(mesh.faces, dtype=np.uint32)))


def case_outline(mesh):
    upward = mesh.triangles[mesh.face_normals[:, 2] > 0.0001]
    projection = union_all([Polygon(t[:, :2]) for t in upward], grid_size=0.005)
    if projection.geom_type == "MultiPolygon":
        projection = max(projection.geoms, key=lambda p: p.area)
    # The USB opening and key wells are deliberately covered by a continuous floor.
    return Polygon(projection.exterior).simplify(0.025)


def release_tab(half_width, side):
    # Cross section through the case end. The tip follows the existing 1 mm roof
    # chamfer and reaches over the flat top by 0.45 mm. The outer ramp cams it open.
    u = SIDE_GAP
    h = ROOF_AT_CLIP
    profile = [(u, FLOOR - 0.40), (u + WALL, FLOOR - 0.40),
               (u + WALL, h + 1.25), (u + WALL - 0.5, h + 1.75),
               (0.00, h + 1.75), (-1.45, h + 0.50), (-1.45, h + 0.24),
               (-1.0, h + 0.24), (u, h + 0.24 - 1.5)]
    # Shear the tab with the roof slope across its width, including the short part
    # buried in the base. Both ends of the root overlap the base.
    tab = cross_section(profile).extrude(CLIP_WIDTH)
    start = CLIP_Y - CLIP_WIDTH / 2
    return tab.transform([[side, 0, 0, side * half_width],
                          [0, 0, 1, start],
                          [0, 1, ROOF_SLOPE, -ROOF_SLOPE * CLIP_WIDTH / 2]])


def build(name, mesh):
    contour = case_outline(mesh)
    w = mesh.bounds[1, 0]
    outer = contour.buffer(SIDE_GAP + WALL, quad_segs=8)
    cavity = contour.buffer(SIDE_GAP, quad_segs=8)
    base = extrude(outer, BASE, FLOOR)
    wall = extrude(outer, FLOOR - 0.10, 0.60) - extrude(cavity, FLOOR - 0.25, 0.75)
    parts = [base]
    for side in (-1, 1):
        # Slots isolate the tab down to the floor so it can flex without bending the rim.
        x = side * w
        slot = box(x - 2.2, CLIP_Y - CLIP_WIDTH / 2 - 0.8,
                   x + 2.2, CLIP_Y + CLIP_WIDTH / 2 + 0.8)
        wall -= extrude(slot, FLOOR - 0.15, 0.75)
        parts.append(release_tab(w, side))
        for y in (16, 56):
            # Four narrow lands touch the housing's underside, outside the PCB outline.
            ends = sorted([side * (w - 1.65), side * (w + SIDE_GAP + 0.55)])
            land = box(ends[0], y - 4.0, ends[1], y + 4.0)
            parts.append(extrude(land, FLOOR - 0.10, SEAT))
    parts.append(wall)
    # Two low, cross-shaped ribs stiffen the skin away from the central electronics.
    # All four ends of each rib are rounded.
    for x in (-0.54 * w, 0.54 * w):
        bead = box(x - 0.15, -5.0, x + 0.15, 72.0).buffer(0.75, quad_segs=6)
        cross_rib = bead
        x0, x1 = sorted([np.sign(x) * 18, np.sign(x) * (w - 6)])
        bead = box(x0, 32, x1, 32.3).buffer(0.75, quad_segs=6)
        parts.append(extrude(cross_rib.union(bead), FLOOR - 0.1, FLOOR + 0.8))
    cover = mf.Manifold.batch_boolean(parts, mf.OpType.Add)
    assert cover.status() == mf.Error.NoError and len(cover.decompose()) == 1
    case = solid_from_mesh(mesh)
    assert case.status() == mf.Error.NoError
    overlap = (cover ^ case).volume()
    assert overlap < 0.005, (name, overlap)
    raw = cover.translate((0, 0, -BASE)).to_mesh()
    result = trimesh.Trimesh(vertices=raw.vert_properties[:, :3], faces=raw.tri_verts)
    path = OUTPUT / f"Endgame_Travel_Cover_{name}.stl"
    result.export(path)
    loaded = trimesh.load_mesh(path)
    assert loaded.is_volume and loaded.body_count == 1 and abs(loaded.bounds[0, 2]) < 1e-5
    print(name, "size mm", np.round(loaded.extents, 2), "volume cm3",
          round(loaded.volume / 1000, 2), "case overlap mm3", round(overlap, 6))


if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True)
    for variant, source in CASES.items():
        build(variant, trimesh.load_mesh(CASE / source))
