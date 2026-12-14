"""Scientific overlay for already-audited camera views, using lab geometry.

Raw images and resulting figures stay local; no generated or corrected data.
Example: python ket-qua/visualize_projection.py --seq sequence_01 --frame 8 --cam cam03 --tracks 2 7
"""
import argparse
import csv
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / "local/matplotlib"))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

sys.path.insert(0, str(ROOT / "scripts"))
from day27_geometry import cuboid_corners, project_box, project_points, velo_to_cam
from fusion_checks_l2 import DEFAULTS, load_context


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seq", required=True, choices=[f"sequence_{n:02d}" for n in range(1,5)])
    parser.add_argument("--frame", required=True, type=int)
    parser.add_argument("--cam", required=True, choices=["cam01", "cam03", "cam05"])
    parser.add_argument("--tracks", required=True, type=int, nargs="+")
    args = parser.parse_args()
    with (ROOT / "ket-qua/audit_log.csv").open(encoding="utf-8", newline="") as f:
        seen = {(r["seq"],int(r["frame"]),r["cam"]) for r in csv.DictReader(f)}
    if (args.seq,args.frame,args.cam) not in seen and (args.seq,args.frame)!=("sequence_01",0):
        parser.error("View must be recorded in audit_log before opening a local figure")
    ctx = load_context(ROOT/"data"/args.seq,dict(DEFAULTS))
    image = plt.imread(ctx["dir"] / f"cameras/{args.cam}/{args.frame:06d}.jpg")
    K = ctx["calib"]["intrinsic"][args.cam]
    E = velo_to_cam(ctx["calib"]["cam_to_velo_by_frame"][args.cam][args.frame])
    detections = np.array(ctx["dets"][args.frame][args.cam])
    centres = (detections[:,:2]+detections[:,2:])/2
    fig, axes = plt.subplots(1,len(args.tracks),figsize=(7*len(args.tracks),5),squeeze=False)
    for tid, ax in zip(args.tracks, axes[0]):
        obj = next(o for o in ctx["tracks"][tid] if o["frame"] == args.frame)
        box = project_box(obj,K,E,ctx["calib"]["image_size"])
        if box is None:
            raise ValueError(f"Track {tid} is outside this camera")
        pix,front = project_points(cuboid_corners(obj),K,E)
        assert front.all()
        centre = (np.array(box[:2])+np.array(box[2:]))/2
        det = detections[np.argmin(np.linalg.norm(centres-centre,axis=1))]
        ax.imshow(image)
        # Corner indices differ by one binary axis bit along each cube edge.
        for a in range(8):
            for bit in [1,2,4]:
                b=a^bit
                if a<b:
                    ax.plot(pix[[a,b],0],pix[[a,b],1],color="#e0362e",lw=1.8)
        ax.add_patch(Rectangle(det[:2],det[2]-det[0],det[3]-det[1],fill=False,ec="#00ced1",lw=1.5,ls="--"))
        bounds = np.r_[np.minimum(box[:2],det[:2]),np.maximum(box[2:],det[2:])]
        ax.set_xlim(max(0,bounds[0]-35),min(image.shape[1],bounds[2]+35))
        ax.set_ylim(min(image.shape[0],bounds[3]+35),max(0,bounds[1]-35))
        group = "moving" if ctx["speeds"][tid]>DEFAULTS["moving_speed_ms"] else "parked"
        dist = np.linalg.norm(centre-(det[:2]+det[2:])/2)
        gate_note = " (outside gate)" if dist > DEFAULTS["match_gate_px"] else ""
        ax.set_title(f"track {tid} ({group}), nearest 2D {dist:.2f} px{gate_note}")
        ax.set_xlabel("image x (px)")
        ax.set_ylabel("image y (px)")
    fig.suptitle(f"{args.seq} / {args.cam} / frame {args.frame}\nRed: lab cuboid projection\nCyan dashed: nearest simulated 2D detection (not ground truth)", fontsize=10)
    fig.tight_layout(rect=[0,0,1,0.90])
    out = ROOT/"local/projection-review"/f"{args.seq}_{args.cam}_{args.frame:06d}.png"
    out.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(out,dpi=140)
    plt.close(fig)
    print(out)


if __name__ == "__main__":
    main()
