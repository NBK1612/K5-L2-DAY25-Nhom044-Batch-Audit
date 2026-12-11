"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0

# ---- Nhom044 thresholds, fixed in audit_plan.md BEFORE the script was run on the six lots. ----
# A lot rule flags a class only when BOTH hold: the class is off against an absolute reference
# (ground, LiDAR points, Table 4.3) AND it is off against the median of the other five lots.
# The second test keeps a model-wide bias (every lot off the same way) out of the lot flags:
# that belongs in model_defect_report.md, and the lot is still Release.
MIN_N = 5            # fewer boxes than this in a class: no statistic at all
MIN_FLAG_N = 10      # fewer boxes than this in a class: evidence only, never a flag
TH_BASE = 0.25       # L-Z: |median(base - ground)| in m
TH_BASE_PEER = 0.20  # L-Z: gap to the other lots' median, m
TH_SIZE_PEER = 0.10  # L-SIZE: |median l/w/h ÷ other lots' median - 1|
TH_SIZE_INSIDE = 0.25  # L-SIZE: share inside Table 4.3 lower than other lots by this much
TH_XY = 0.30         # L-XY: length of the shift that best fills boxes with LiDAR points, m
TH_XY_PEER = 0.25    # L-XY: distance of that shift from the other lots' shift, m
XY_STEP, XY_RANGE = 0.1, 1.2  # L-XY: shift grid searched in x and y, m
TH_YAW_PEER = 0.30   # L-YAW: share of Cyclists reversed against the nearest Car, above the other lots' median
TH_YAW_EGO_PEER = 0.40  # L-YAW: share of a class heading against the ego car, away from the other lots' median
CYCLIST_CAR_R = 8.0  # L-YAW: radius for the nearest Car of a Cyclist, m
REVERSED_DEG = 135.0  # L-YAW: yaw gap that counts as reversed
TH_RATE_PEER = 0.30  # L-OTHER: E6 (few points) or duplicate rate above the other lots' median
DUP_DIST = 0.5       # L-OTHER: two boxes of one class in one frame closer than this, m


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.boxes = boxes
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}
        self._memo = {}
        self.peers = []  # LotContext of the other lots, filled in by run()

    def memo(self, key, compute):
        if key not in self._memo:
            self._memo[key] = compute()
        return self._memo[key]

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        return self.memo(("in", id(box)), lambda: self._points_in(box))

    def _points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        return self.memo(("ground", id(box)), lambda: self._ground_z(box))

    def _ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def by_class(boxes):
    groups = {}
    for box in boxes:
        groups.setdefault(box["label"], []).append(box)
    return groups


def med(values, digits=3):
    values = [v for v in values if v is not None]
    return round(float(statistics.median(values)), digits) if values else None


def peer_median(ctx, stats, cls, key):
    """Median of one statistic over the other lots; None when no other lot has it."""
    return med(stats(p).get(cls, {}).get(key) for p in ctx.peers)


def result(flagged, lot_type, evidence):
    evidence["flagged_classes"] = flagged
    return {"flag": bool(flagged), "type": lot_type if flagged else "L-NONE", "evidence": evidence}


def heading_gap(a, b):
    """Yaw difference in degrees, 0–180, head and tail kept apart."""
    gap = abs(a - b) % math.tau
    return math.degrees(min(gap, math.tau - gap))


# -- L-Z: box base against the ground ring around the box (REF_BASE when the ring is too sparse).

def stats_base(ctx):
    def compute():
        out = {}
        for cls, group in by_class(ctx.boxes).items():
            if len(group) < MIN_N:
                continue
            gaps = [base(b) - g for b in group if (g := ctx.ground_z(b)) is not None]
            if len(gaps) >= MIN_N:
                offset, source = med(gaps), "ground"
            else:
                offset, source = round(statistics.median(map(base, group)) - REF_BASE[cls], 3), "REF_BASE"
            out[cls] = {"n": len(group), "median_base": med(map(base, group)), "n_ground": len(gaps),
                        "offset": offset, "source": source}
        return out
    return ctx.memo("stats_base", compute)


def batch_rule_base(lot, ctx):
    """Median (box base - ground) per class: off the ground by TH_BASE and off the other lots by TH_BASE_PEER."""
    evidence, flagged = {}, []
    for cls, s in stats_base(ctx).items():
        key = cls.lower()
        peer = peer_median(ctx, stats_base, cls, "offset")
        evidence.update({f"n_{key}": s["n"], f"median_base_{key}": s["median_base"], f"ref_{key}": REF_BASE[cls],
                         f"base_minus_ground_{key}": s["offset"], f"offset_source_{key}": s["source"],
                         f"n_ground_{key}": s["n_ground"], f"peer_base_minus_ground_{key}": peer})
        if (s["n"] >= MIN_FLAG_N and abs(s["offset"]) > TH_BASE
                and (peer is None or abs(s["offset"] - peer) > TH_BASE_PEER)):
            flagged.append(cls)
            evidence[f"suggest_dz_{key}"] = round(-(s["offset"] - (peer or 0.0)), 2)
    return result(flagged, "L-Z", evidence)


# -- L-SIZE: median length, width, height per class against the other lots, and Table 4.3.

def stats_size(ctx):
    def compute():
        out = {}
        for cls, group in by_class(ctx.boxes).items():
            if len(group) < MIN_N:
                continue
            inside = sum(all(lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", SIZES[cls])) for b in group)
            out[cls] = {"n": len(group), "inside": round(inside / len(group), 3),
                        **{k: med(b[k] for b in group) for k in "lwh"}}
        return out
    return ctx.memo("stats_size", compute)


def batch_rule_size(lot, ctx):
    """Median l/w/h off the other lots by TH_SIZE_PEER, or share inside Table 4.3 down by TH_SIZE_INSIDE."""
    evidence, flagged = {}, []
    for cls, s in stats_size(ctx).items():
        key, off = cls.lower(), False
        evidence.update({f"n_{key}": s["n"], f"inside_4_3_{key}": s["inside"]})
        peer_inside = peer_median(ctx, stats_size, cls, "inside")
        evidence[f"peer_inside_4_3_{key}"] = peer_inside
        for k in "lwh":
            peer = peer_median(ctx, stats_size, cls, k)
            evidence[f"median_{k}_{key}"] = s[k]
            evidence[f"peer_median_{k}_{key}"] = peer
            if peer:
                ratio = s[k] / peer
                evidence[f"ratio_{k}_{key}"] = round(ratio, 3)
                if abs(ratio - 1) > TH_SIZE_PEER:
                    off = True
                    evidence[f"suggest_scale_{k}_{key}"] = round(1 / ratio, 3)
        if peer_inside is not None and peer_inside - s["inside"] > TH_SIZE_INSIDE:
            off = True
        if off and s["n"] >= MIN_FLAG_N:
            flagged.append(cls)
    return result(flagged, "L-SIZE", evidence)


# -- L-XY: the horizontal shift that best fills each class's boxes with LiDAR points.

_GRID = np.round(np.arange(-XY_RANGE, XY_RANGE + XY_STEP / 2, XY_STEP), 3)
SHIFTS = np.array([(dx, dy) for dx in _GRID for dy in _GRID], dtype="f4")
ZERO = int(np.flatnonzero((SHIFTS[:, 0] == 0) & (SHIFTS[:, 1] == 0))[0])


def fill_curve(ctx, box):
    """For every shift in SHIFTS, the share of the object's points inside the shifted box (1 at the best)."""
    pts = ctx.points(box["frame"])
    rel = pts[:, :2] - np.array([box["x"], box["y"]], dtype="f4")
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    u, v = c * rel[:, 0] + s * rel[:, 1], -s * rel[:, 0] + c * rel[:, 1]
    ground = ctx.ground_z(box)
    floor = (ground if ground is not None else base(box)) + 0.2
    top = max(box["z"] + box["h"] / 2, floor + box["h"]) + 0.5
    pad = XY_RANGE * 1.5
    keep = ((np.abs(u) <= box["l"] / 2 + pad) & (np.abs(v) <= box["w"] / 2 + pad)
            & (pts[:, 2] > floor) & (pts[:, 2] < top))
    local = rel[keep][::max(1, int(keep.sum()) // 1500 + 1)]
    if len(local) < 10:
        return None
    d = local[None, :, :] - SHIFTS[:, None, :]
    inside = ((np.abs(c * d[..., 0] + s * d[..., 1]) <= box["l"] / 2)
              & (np.abs(-s * d[..., 0] + c * d[..., 1]) <= box["w"] / 2))
    counts = inside.sum(axis=1)
    return counts / counts.max() if counts.max() >= 10 else None


def stats_xy(ctx):
    def compute():
        out = {}
        for cls, group in by_class(ctx.boxes).items():
            curves = [c for b in group if (c := fill_curve(ctx, b)) is not None]
            if len(curves) < MIN_N:
                continue
            total = np.sum(curves, axis=0)
            best = SHIFTS[total >= 0.98 * total.max()].mean(axis=0)
            out[cls] = {"n": len(curves), "dx": round(float(best[0]), 2), "dy": round(float(best[1]), 2),
                        "fill_at_zero": round(float(total[ZERO] / total.max()), 3)}
        return out
    return ctx.memo("stats_xy", compute)


def batch_rule_xy(lot, ctx):
    """Best-filling shift longer than TH_XY and away from the other lots' shift by TH_XY_PEER."""
    evidence, flagged = {}, []
    for cls, s in stats_xy(ctx).items():
        key = cls.lower()
        pdx, pdy = (peer_median(ctx, stats_xy, cls, k) for k in ("dx", "dy"))
        shift = math.hypot(s["dx"], s["dy"])
        evidence.update({f"n_{key}": s["n"], f"best_dx_{key}": s["dx"], f"best_dy_{key}": s["dy"],
                         f"fill_at_zero_{key}": s["fill_at_zero"], f"peer_dx_{key}": pdx, f"peer_dy_{key}": pdy})
        if (s["n"] >= MIN_FLAG_N and shift > TH_XY
                and (pdx is None or math.hypot(s["dx"] - pdx, s["dy"] - pdy) > TH_XY_PEER)):
            flagged.append(cls)
            evidence[f"suggest_dx_{key}"] = round(s["dx"] - (pdx or 0.0), 2)
            evidence[f"suggest_dy_{key}"] = round(s["dy"] - (pdy or 0.0), 2)
    return result(flagged, "L-XY", evidence)


# -- L-YAW: Cyclists reversed against the nearest Car; share of each class heading against the ego car.

def stats_yaw(ctx):
    def compute():
        out = {}
        gaps = []
        for b in ctx.boxes:
            if b["label"] != "Cyclist":
                continue
            cars = [o for o in ctx.neighbors(b, CYCLIST_CAR_R) if o["label"] == "Car"]
            if cars:
                car = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
                gaps.append(heading_gap(b["yaw"], car["yaw"]))
        if gaps:
            out["Cyclist~Car"] = {"n": len(gaps),
                                  "reversed": round(sum(g > REVERSED_DEG for g in gaps) / len(gaps), 3)}
        for cls, group in by_class(ctx.boxes).items():
            # Ego car heads to -y. Along the road (|sin yaw| > 0.7), count boxes heading to +y.
            along = [b for b in group if abs(math.sin(b["yaw"])) > 0.7]
            if len(along) >= MIN_N:
                out[cls] = {"n": len(along),
                            "reversed": round(sum(math.sin(b["yaw"]) > 0 for b in along) / len(along), 3)}
        return out
    return ctx.memo("stats_yaw", compute)


def batch_rule_yaw(lot, ctx):
    """Reversed share above the other lots' median by TH_YAW_PEER. A flag is a sign only: confirm on camera twice."""
    evidence, flagged = {}, []
    for cls, s in stats_yaw(ctx).items():
        key = cls.lower().replace("~", "_vs_")
        peer = peer_median(ctx, stats_yaw, cls, "reversed")
        evidence.update({f"n_{key}": s["n"], f"reversed_{key}": s["reversed"], f"peer_reversed_{key}": peer})
        if peer is None or s["n"] < MIN_FLAG_N:
            continue
        gap = s["reversed"] - peer
        if (gap > TH_YAW_PEER) if cls == "Cyclist~Car" else (abs(gap) > TH_YAW_EGO_PEER):
            flagged.append(cls)
    if flagged:
        evidence["suggest"] = "dyaw 3.1416 trên class bị lật, sau khi xem camera ít nhất 2 box"
    return result(flagged, "L-YAW", evidence)


# -- L-OTHER and the E-code rates: few points (E6), duplicates, plus E2/E3 rates for the report.

def stats_rates(ctx):
    def compute():
        out = {}
        for cls, group in by_class(ctx.boxes).items():
            if len(group) < MIN_N:
                continue
            dup = sum(any(o is not b and o["label"] == cls
                          and math.hypot(o["x"] - b["x"], o["y"] - b["y"]) < DUP_DIST
                          for o in ctx.by_frame[b["frame"]]) for b in group)
            out[cls] = {"n": len(group), "dup": round(dup / len(group), 3)}
            for code, rule in (("e2", rule_base), ("e3", rule_size), ("e6", rule_points)):
                out[cls][code] = round(sum(bool(rule(b, ctx)) for b in group) / len(group), 3)
        return out
    return ctx.memo("stats_rates", compute)


def batch_rule_rates(lot, ctx):
    """E6 or duplicate rate above TH_RATE_PEER and above the other lots' median by the same margin."""
    evidence, flagged = {}, []
    for cls, s in stats_rates(ctx).items():
        key = cls.lower()
        evidence[f"n_{key}"] = s["n"]
        off = False
        for code in ("e2", "e3", "e6", "dup"):
            peer = peer_median(ctx, stats_rates, cls, code)
            evidence[f"{code}_rate_{key}"] = s[code]
            evidence[f"peer_{code}_rate_{key}"] = peer
            if code in ("e6", "dup") and s[code] > TH_RATE_PEER and s[code] - (peer or 0.0) > TH_RATE_PEER:
                off = True
        if off and s["n"] >= MIN_FLAG_N:
            flagged.append(cls)
    return result(flagged, "L-OTHER", evidence)


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    contexts = {name: LotContext(lot_dir, read_lot(path)) for name, (lot_dir, path) in lots.items()}
    for name, ctx in contexts.items():
        ctx.peers = [other for other_name, other in contexts.items() if other_name != name]
    for name, ctx in contexts.items():
        boxes = ctx.boxes
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries, quiet = [], {}
        for rule_name, rule in lot_rules:
            out = rule(boxes, ctx)
            if out.get("type") not in LOT_TYPES or not isinstance(out.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if out.get("flag"):
                entries.append({"lot": name, "flag": True, "type": out["type"],
                                "evidence": out.get("evidence", {}), "rule": rule_name})
            else:
                quiet[rule_name] = out.get("evidence", {})
        # A lot with no flag still carries every rule's numbers, so it can be compared with the others.
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": quiet}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def lot_table(report):
    """One line per lot and rule: the numbers behind each lot rule, for comparing lots side by side."""
    lines = []
    for entry in report:
        groups = ({entry["rule"]: entry["evidence"]} if entry["flag"] else entry["evidence"])
        for rule_name, ev in groups.items():
            keep = {k: v for k, v in ev.items() if not k.startswith(("peer_", "n_", "ref_", "offset_source"))}
            lines.append(f"{entry['lot']} | {entry['type'] if entry['flag'] else '-'} | {rule_name} | "
                         + ", ".join(f"{k}={v}" for k, v in keep.items()))
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    print("\nlot | cờ | quy tắc | số liệu")
    print("\n".join(lot_table(report)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
