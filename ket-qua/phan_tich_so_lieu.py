"""Summarize practice 01-04; --holdout appends measurements after the locked run.

Run from the repository root: python ket-qua/phan_tich_so_lieu.py
Uses the assignment's geometry, matching gate and parked/moving definition.
Never opens camera images or reruns flag rules. Measurements require review.
"""
import argparse
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from fusion_checks_l2 import DEFAULTS, load_context, runs
from day27_geometry import points_in_box, read_pcd_xyz


def write_csv(name, rows):
    path = ROOT / "ket-qua" / name
    if path.exists():
        with path.open(encoding="utf-8",newline="") as f:
            previous = list(csv.DictReader(f))
        replaced = {r["seq"] for r in rows}
        rows = [r for r in previous if r["seq"] not in replaced] + rows
    with (ROOT / "ket-qua" / name).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def median(values):
    return round(float(np.median(values)), 3) if values else ""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--holdout",action="store_true")
    args = parser.parse_args()
    if args.holdout:
        record = json.loads((ROOT / "local/holdout_run.json").read_text(encoding="utf-8"))
        assert record["status"] == "completed" and record["preexisting_lock_tag"]
    frame_rows, camera_rows, track_rows = [], [], []
    for number in ([5] if args.holdout else range(1,5)):
        ctx = load_context(ROOT / "data" / f"sequence_{number:02d}", dict(DEFAULTS))
        for cam in sorted(ctx["calib"]["intrinsic"]):
            selected = [r for r in ctx["residuals"] if r["cam"] == cam]
            for frame in sorted({r["frame"] for r in selected}):
                items = [r for r in selected if r["frame"] == frame]
                parked = [r["px"] for r in items if not r["moving"]]
                moving = [r["px"] for r in items if r["moving"]]
                frame_rows.append(dict(seq=ctx["seq"], cam=cam, frame=frame,
                    parked_n=len(parked), moving_n=len(moving), parked_median_px=median(parked),
                    moving_median_px=median(moving),
                    gap_px=round(float(np.median(moving)-np.median(parked)), 3) if parked and moving else "",
                    all_median_px=median([r["px"] for r in items])))
            windows = [("all", 0, 19), ("first_half", 0, 9), ("second_half", 10, 19)]
            if number == 5:
                windows += [("before_calib",0,11),("calib_interval",12,19)]
            for label, start, end in windows:
                items = [r for r in selected if start <= r["frame"] <= end]
                parked = [r["px"] for r in items if not r["moving"]]
                moving = [r["px"] for r in items if r["moving"]]
                camera_rows.append(dict(seq=ctx["seq"], cam=cam, window=label,
                    frame_from=start, frame_to=end, parked_n=len(parked), moving_n=len(moving),
                    parked_median_px=median(parked), moving_median_px=median(moving),
                    gap_px=round(float(np.median(moving)-np.median(parked)), 3) if parked and moving else ""))
        clouds = {f["frame"]: read_pcd_xyz(ctx["dir"] / f"lidar/{f['frame']:06d}.pcd") for f in ctx["labels"]}
        for tid, objects in sorted(ctx["tracks"].items()):
            counts, steps, jumps = [], [], []
            for obj in objects:
                cloud = clouds[obj["frame"]]
                above_floor = cloud[cloud[:, 2] > obj["z"] - obj["h"] / 2 + 0.2]
                counts.append((obj["frame"], points_in_box(above_floor, obj)))
            for a, b in zip(objects, objects[1:]):
                steps.append(math.hypot(b["x"]-a["x"], b["y"]-a["y"])/max(b["t"]-a["t"], 1e-6))
                jumps.append(math.degrees(abs((b["yaw"]-a["yaw"]+math.pi) % (2*math.pi)-math.pi)))
            low = [frame for frame, count in counts if count < DEFAULTS["min_points"]]
            track_rows.append(dict(seq=ctx["seq"], track_id=tid, frame_from=objects[0]["frame"],
                frame_to=objects[-1]["frame"], frames=len(objects),
                median_speed_ms=round(ctx["speeds"][tid], 3), max_step_speed_ms=round(max(steps, default=0), 3),
                max_yaw_jump_deg=round(max(jumps, default=0), 3),
                min_points=min(n for _, n in counts), median_points=median([n for _, n in counts]),
                low_support_frames=len(low), longest_low_support_run=max((b-a+1 for a,b in runs(low)), default=0),
                l_min=round(min(o["l"] for o in objects), 3), l_max=round(max(o["l"] for o in objects), 3)))
    write_csv("frame_residuals.csv", frame_rows)
    write_csv("residual_summary.csv", camera_rows)
    write_csv("track_diagnostics.csv", track_rows)
    print("Updated frame_residuals.csv, residual_summary.csv, track_diagnostics.csv; no flag rule rerun.")


if __name__ == "__main__":
    main()
