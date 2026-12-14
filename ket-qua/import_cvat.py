"""Import selected Day27 sequences via CVAT SDK; never save the password.

  .venv/Scripts/python.exe ket-qua/import_cvat.py --password-gui
  .venv/Scripts/python.exe ket-qua/import_cvat.py --preflight

Use --sequences 5 only after the locked holdout checker run.
Existing nonempty tasks are verified, never overwritten. No camera is opened.
"""
import argparse
import csv
import getpass
import math
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from push_cvat_labels import LABEL_SPEC, build_tracks_payload, push_into_task, _frame_map_from_task


def verify(task, labels):
    car = next(label for label in task.get_labels() if label.name == "Car")
    spec = next(a.id for a in car.attributes if a.name == "track_id")
    expected = build_tracks_payload(labels, _frame_map_from_task(task), car.id, spec)
    ann = task.get_annotations()
    if ann.shapes or ann.tags:
        raise RuntimeError(f"Task {task.id}: co shape/tag ngoai track; giu nguyen de kiem thu cong")
    actual = {next(a.value for a in t.attributes if a.spec_id == spec): t for t in ann.tracks}
    if len(actual) != len(expected) or len(actual) != len(ann.tracks):
        raise RuntimeError(f"Task {task.id}: so track khong khop nguon")
    for tr in expected:
        actual_track = actual[tr["attributes"][0]["value"]]
        source_shapes = {s["frame"]: s for s in tr["shapes"]}
        actual_shapes = {s.frame: s for s in actual_track.shapes}
        if set(source_shapes) != set(actual_shapes) or len(actual_shapes) != len(actual_track.shapes):
            raise RuntimeError(f"Task {task.id}: frame/keyframe khong khop nguon")
        for frame, source in source_shapes.items():
            current = actual_shapes[frame]
            if (getattr(current.type, "value", current.type) != "cuboid" or current.outside != source["outside"]
                or len(current.points) != 16 or not all(math.isclose(a, b, abs_tol=1e-6)
                    for a, b in zip(current.points, source["points"]))):
                raise RuntimeError(f"Task {task.id}: cuboid khong khop nguon tai frame {frame}")
    return len(expected), sum(len(t["shapes"]) for t in expected)


def import_or_verify(task, labels, name):
    existing = task.get_annotations()
    if existing.shapes or existing.tracks or existing.tags:
        print(f"READ ONLY {name}: task {task.id} da co nhan; chi doi chieu", flush=True)
        return verify(task, labels)
    push_into_task(task, labels, task_name=name)
    return verify(task, labels)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="http://localhost:8080")
    parser.add_argument("--user", default="tienvinh")
    parser.add_argument("--password-gui", action="store_true", help="Local masked password dialog")
    parser.add_argument("--preflight", action="store_true", help="Check files without login or changes")
    parser.add_argument("--sequences", nargs="+", type=int, choices=range(1,6), default=[1,2,3,4])
    args = parser.parse_args()
    if 5 in args.sequences and not (ROOT / "local/holdout_run.json").is_file():
        parser.error("Sequence05 requires the completed locked holdout run")
    zip_dir = Path((ROOT / "local/cvat_zip_dir.txt").read_text(encoding="utf-8").strip())
    inputs = []
    for number in sorted(set(args.sequences)):
        seq = ROOT / "data" / f"sequence_{number:02d}"
        archive = zip_dir / f"seq{number:02d}.zip"
        if not (seq / "labels.json").is_file() or not archive.is_file():
            parser.error(f"Thieu dau vao cua {seq.name}")
        inputs.append((seq, archive, f"D27-T018-seq{number:02d}"))
    if args.preflight:
        for seq, archive, name in inputs:
            print(f"READY {name}: labels.json + {archive.name}")
        return 0
    password = os.environ.get("CVAT_PASSWORD")
    if not password and args.password_gui:
        import tkinter as tk
        from tkinter import simpledialog
        window = tk.Tk()
        window.withdraw()
        window.attributes("-topmost", True)
        password = simpledialog.askstring("CVAT local - import Day 27",
            f"Tai khoan: {args.user}\nServer: {args.host}\nNhap mat khau (chi dung trong phien nay):",
            show="*", parent=window)
        window.destroy()
    elif not password:
        password = getpass.getpass(f"Mat khau CVAT ({args.user}): ")
    if not password:
        print("Da huy; chua thay doi CVAT.", flush=True)
        return 2
    from cvat_sdk import make_client
    try:
        client = make_client(args.host, credentials=(args.user, password))
    except Exception:
        print("Khong dang nhap duoc CVAT. Kiem lai tai khoan/mat khau; khong gui mat khau vao chat.", flush=True)
        return 2
    del password
    output = ROOT / "ket-qua/cvat_tasks.csv"
    fields = ["seq", "task_name", "task_id", "frames", "tracks_verified", "keyframes_verified", "url"]
    results = {}
    if output.exists():
        with output.open(encoding="utf-8",newline="") as handle:
            results = {r["seq"]: r for r in csv.DictReader(handle)}
    with client:
        for seq, archive, name in inputs:
            matches = [t for t in client.tasks.list() if t.name == name]
            if len(matches) > 1:
                raise RuntimeError(f"Trung ten {name}; dung de tranh nap nham task")
            if matches:
                task = client.tasks.retrieve(matches[0].id)
                if not task.size:
                    raise RuntimeError(f"Task {task.id} chua nhap xong du lieu; cho xu ly xong")
            else:
                task = client.tasks.create_from_data(spec={"name": name, "labels": LABEL_SPEC},
                                                     resources=[str(archive)])
            tracks, shapes = import_or_verify(task, seq / "labels.json", name)
            results[seq.name] = dict(seq=seq.name, task_name=name, task_id=task.id, frames=task.size,
                tracks_verified=tracks, keyframes_verified=shapes, url=f"{args.host}/tasks/{task.id}")
            print(f"VERIFIED {name}: task {task.id}, {task.size} frames, {tracks} tracks, {shapes} keyframes", flush=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle,fieldnames=fields)
        writer.writeheader()
        writer.writerows(results[key] for key in sorted(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
