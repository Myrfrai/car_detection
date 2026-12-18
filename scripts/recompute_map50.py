"""Offline single-class AP at IoU 0.50, matching the Colab evaluation."""
import argparse
import csv
import json
import math
import statistics
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "results" / "final_test"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def area(box):
    x, y, right, bottom = box
    return max(0, right - x) * max(0, bottom - y)


def iou(a, b):
    intersection = area((max(a[0], b[0]), max(a[1], b[1]),
                         min(a[2], b[2]), min(a[3], b[3])))
    return intersection / (area(a) + area(b) - intersection + 1e-9)


def evaluate(gt, predictions, threshold):
    if gt.keys() != predictions.keys():
        raise ValueError("Prediction and ground-truth image names differ")
    total = sum(map(len, gt.values()))
    if not total:
        raise ValueError("AP requires at least one ground-truth car")
    # Stable ordering preserves the notebook's tie break for identical scores.
    ranked = [(p["confidence"], name, p["bbox"])
              for name, rows in predictions.items() for p in rows]
    ranked.sort(key=lambda row: -row[0])
    available = {name: list(boxes) for name, boxes in gt.items()}
    hits = tp = fp = 0
    precision_at_recall = [0.0] * 101
    for rank, (score, name, box) in enumerate(ranked, 1):
        boxes = available[name]
        overlaps = [iou(box, target) for target in boxes]
        match = max(overlaps, default=0.0)
        if match >= 0.5:
            boxes.pop(overlaps.index(match))
            hits += 1
            # Only a true positive can raise precision at a given recall.
            for k in range(101):
                if k * 0.01 > hits / total:
                    break
                precision_at_recall[k] = max(precision_at_recall[k], hits / rank)
            if score >= threshold:
                tp += 1
        elif score >= threshold:
            fp += 1
    return 100 * statistics.mean(precision_at_recall), (tp, fp, total - tp)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT)
    parser.add_argument("--check", action="store_true", help="Compare with Colab CSV")
    args = parser.parse_args()
    root = args.data
    gt = read(root / "ground_truth.json")
    cfg = read(root / "evaluation_config.json")
    if cfg["matching_iou"] != 0.5:
        raise ValueError("Expected matching IoU 0.50")
    if args.check:
        with (root / "test_all_runs.csv").open(encoding="utf-8", newline="") as f:
            reference = {row["Experiment"]: row for row in csv.DictReader(f)}
    groups = {640: {}, 960: {}}
    for name, size, seed in cfg["experiments"]:
        preds = read(root / "predictions" / (name + ".json"))
        if any(p["class_id"] != 0 or not 0 <= p["confidence"] <= 1
               for rows in preds.values() for p in rows):
            raise ValueError(f"Invalid class or confidence in {name}")
        ap, counts = evaluate(gt, preds, cfg["confidence_threshold"])
        if args.check:
            row = reference[name]
            expected = tuple(int(row[k]) for k in ("TP", "FP", "FN"))
            if counts != expected or not math.isclose(ap, float(row["mAP50"]), abs_tol=1e-8):
                raise ValueError(f"Colab mismatch for {name}")
        groups[size][seed] = ap
        print(f"{name:24} mAP50 {ap:.4f}%  TP/FP/FN {counts}")
    for size, group in groups.items():
        if set(group) != {42, 123, 2026}:
            raise ValueError(f"Missing or unexpected seeds at {size}")
        values = group.values()
        print(f"{size}: {statistics.mean(values):.2f} +/- {statistics.stdev(values):.2f}%")
    delta = statistics.mean(groups[960].values()) - statistics.mean(groups[640].values())
    print(f"960 minus 640: {delta:+.2f} percentage points")
    if args.check:
        print("All mAP50 and TP/FP/FN values match Colab.")


if __name__ == "__main__":
    main()
