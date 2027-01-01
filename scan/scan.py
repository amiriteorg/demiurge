"""One recording in, one home copy out.

    python scan.py RECORDING OUT_FOLDER [--texel 2] [--voxel 8] [--sensor 8] [--model large] [--plain] [--no-photos]
                                     [--keep-people]

RECORDING is a .scan from Bonk Scan 0.2, a .bonkcap from an older one (its .photos file beside it is used
too) or an ARKitScenes folder.
OUT_FOLDER gets surface.ply (for measuring: only what trusted readings show), home.obj/.png (for looking
at: painted, with doubtful places filled in), poses.npz and report.json.
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np
import open3d as o3d

import poses as ps
import texture as tx
from fit import outsiders
from fuse import calmness, drop_crumbs, fuse
from load import load
from match import Learned, Sift
from people import finder, give_back, leftovers, take_out
from sharpen import LARGE, SMALL, model, sharpen


def keep_calmest(F, most=400):
    """Long recordings have more photos than the work is worth: keep the calmest one of each stretch of time."""
    P = [i for i, f in enumerate(F) if f.extra.get("sharp_photo")]
    if len(P) > most:
        calm, best, every = calmness(F), {}, (F[P[-1]].time - F[P[0]].time) / (most - 1)
        for i in P:
            k = int((F[i].time - F[P[0]].time) / every)
            if k not in best or calm[i] > calm[best[k]]:
                best[k] = i
        for i in set(P) - set(best.values()):
            F[i].extra = F[i].extra | {"sharp_photo": False}
        P = list(best)
    return len(P)


def process(path, out, texel=0.002, voxel=0.008, photos=True, faces=200_000, settings=None, hold_out=0, log=print, which="large", keep_people=False):
    """`which`: the depth model, "large" or "small"; None uses no learned model at all, and then nobody is cut out."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    F = load(path, 0.1)
    log(f"{len(F)} depth frames, {sum(bool(f.extra.get('sharp_photo')) for f in F)} photos")
    photos = photos and any(f.extra.get("sharp_photo") for f in F)
    if (n := keep_calmest(F)) < sum(f._photo is not None for f in F):
        log(f"using the {n} calmest, spread over the whole recording")
    match = None
    if photos and which:
        sharpen(F, model(LARGE if which == "large" else SMALL), log)
        if not keep_people:
            take_out(F, finder(), log)
        match = Learned()
    elif photos:
        match = Sift()
    log(f"({time.time() - t0:.0f} s)")
    few = [f for i, f in enumerate(F) if i % 2 == 0 or f.extra.get("sharp_photo")]
    P, rep = ps.correct(few, settings or ps.Settings(), log, match)
    P = ps.spread_to(F, few, P)
    log(f"drift taken out: up to {rep['largest_move_mm']} mm and {rep['largest_turn_deg']} degrees; "
        f"depth sensor corrected by {1000 * rep['depth'][1]:+.1f} mm  ({time.time() - t0:.0f} s)")
    give_back(F, P, rep["depth"], log)
    out_of_place = outsiders(F, P, rep["depth"])
    np.savez(out / "poses.npz", poses=np.array(P), times=np.array([f.time for f in F]), depth=rep["depth"], used=~out_of_place)
    rep["pictures"], rep["left_out"] = len(F), int(out_of_place.sum())
    log(f"{rep['left_out']} of {len(F)} pictures left out, because the others contradict them  ({time.time() - t0:.0f} s)")
    F, P = [f for f, b in zip(F, out_of_place) if not b], [p for p, b in zip(P, out_of_place) if not b]
    m = fuse(F, voxel=voxel, poses=P, bias=rep["depth"], whole=photos)
    m, whole = m if photos else (m, None)
    for x in (m, whole):
        if x is not None:
            x.remove_vertices_by_mask(leftovers(x.vertices, F, P, rep["depth"]))
    m = drop_crumbs(m)
    o3d.io.write_triangle_mesh(str(out / "surface.ply"), m)
    log(f"surface: {len(m.triangles)} triangles, {m.get_surface_area():.0f} m2  ({time.time() - t0:.0f} s)")
    held = []
    if photos:
        whole = drop_crumbs(whole)
        rep["doubtful_m2"] = round(whole.get_surface_area() - m.get_surface_area(), 1)
        log(f"for looking at: {rep['doubtful_m2']} m2 more, from readings that the sensor doubts")
        s = whole.filter_smooth_taubin(5)  # the sensor's ripple costs triangles and shows nothing real
        s = s.simplify_quadric_decimation(faces) if len(s.triangles) > faces else s
        s = drop_crumbs(s)
        s.compute_vertex_normals()
        scene = tx.caster(s)
        V = tx.pick(F, P)
        if hold_out:
            held, V = V[hold_out // 2 :: hold_out], [v for i, v in enumerate(V) if i % hold_out != hold_out // 2]
        log(f"{len(V)} photos used, {len(held)} kept back  ({time.time() - t0:.0f} s)")
        t = tx.paint(s, [tx.View(f, p, q, scene) for f, p, q in V], texel, log)
        tx.write_obj(t, out / "home.obj")
        rep["painted"] = t["painted"]
        log(f"painted; the photos show {100 * t['painted']:.0f} % of the surface well, backs and hidden corners included  ({time.time() - t0:.0f} s)")
        rep["seconds"] = round(time.time() - t0)
        json.dump(rep, open(out / "report.json", "w"), indent=1)
        return F, P, rep, m, t, held
    rep["seconds"] = round(time.time() - t0)
    json.dump(rep, open(out / "report.json", "w"), indent=1)
    return F, P, rep, m, None, held


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("recording"), a.add_argument("out")
    a.add_argument("--texel", type=float, default=2, help="size of one dot of the texture, mm")
    a.add_argument("--voxel", type=float, default=8, help="size of one cube of the surface, mm")
    a.add_argument("--sensor", type=float, help="how much too near your depth sensor reads, mm. Without it, the recording itself decides: about 8")
    a.add_argument("--model", choices=("large", "small"), default="large", help="small is seven times as fast and nearly as good")
    a.add_argument("--plain", action="store_true", help="without learned models: no sharper depth, and fewer details found in the photos")
    a.add_argument("--keep-people", action="store_true", help="leave people and pets in the copy")
    a.add_argument("--no-photos", action="store_true", help="use the depth pictures only, and paint nothing")
    a = a.parse_args()
    process(a.recording, a.out, a.texel / 1000, a.voxel / 1000, not a.no_photos,
            settings=None if a.sensor is None else ps.Settings(offset_mm=a.sensor, offset_sd_mm=0.05), which=None if a.plain else a.model,
            keep_people=a.keep_people)
