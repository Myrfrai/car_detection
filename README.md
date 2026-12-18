# Car detection on winter street photos

Does increasing the input size from 640 to 960 improve YOLOv8n detection on personal phone photos? The main comparison uses the same Snowy-weather training subset for both resolutions.

## Dataset

Training data from [Snowy-weather v3](https://universe.roboflow.com/weatherdetection/snowy-weather/dataset/3) by weatherdetection, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

[YOLO configuration](dataset/data.yaml) В· [Sources, license and selection method](dataset/SOURCES.md)

| Split | Images | Car boxes | Images without car labels |
| --- | ---: | ---: | ---: |
| Train | 500 | 2,199 | 25 |
| Validation | 32 | 202 | 3 |
| Test | 80 | 438 | 10 |

The only class is `0: car`. Each row contains the class ID, center x, center y, width and height in normalized YOLO coordinates. Images without car annotations have empty label files. Use validation for model selection and confidence thresholds. Keep test sealed until the final comparison.

## Reproduce the test result

Run from the repository root with Python 3.10 or later. No packages, weights, images, GPU or network are needed for scoring.

```bash
python scripts/recompute_map50.py --check
```

Without `--check` the script reads only [configuration](results/final_test/evaluation_config.json), [ground truth](results/final_test/ground_truth.json) and [predictions](results/final_test/predictions). With it, the script also verifies every AP and TP/FP/FN count against [Colab output](results/final_test/test_all_runs.csv).

## Final test results

Mean ± sample SD across seeds 42, 123 and 2026, in percent.

| Metric | 640 | 960 |
|---|---:|---:|
| AP@0.50 | 49.22 ± 0.90 | 56.73 ± 4.71 |
| AP@0.50:0.95 | 27.60 ± 0.80 | 32.11 ± 1.87 |
| Precision | 73.06 ± 0.45 | 72.29 ± 4.70 |
| Recall | 42.09 ± 1.13 | 50.53 ± 5.71 |
| F1 | 53.40 ± 0.84 | 59.20 ± 2.47 |

The larger input gained 7.51 percentage points in mean AP@0.50. All three [paired runs](results/final_test/test_seed_comparison.csv) improved, with more variation at 960. The [12 examples](results/final_test/error_analysis/README.md) use seed 42, the pair with the largest gain. On the ten empty images each model produced false detections on one image.

![Test comparison](results/final_test/final_test_comparison.png)

### Evaluation protocol

The [validation sweep](results/analysis/threshold_summary.csv) tested 19 thresholds from 0.05 through 0.95. A shared 0.20 maximized mean F1 (61.44%). Precision, recall and F1 use this cutoff. AP uses all saved detections down to 0.001 after NMS at IoU 0.70, capped at 300 per image.

Boxes use pixel coordinates [left, top, right, bottom]. Sort detections by descending confidence, keeping file order for ties. Match each to the highest-IoU unused ground truth in its image if IoU reaches 0.50. Extra boxes count as false positives. Average interpolated precision at 101 recall levels, assigning zero to unreachable levels. For one class AP equals mAP. Validation used the Ultralytics validator and test used the notebook's custom evaluator.

## Trained Model Weights

Open [runs on Google Drive](https://drive.google.com/drive/folders/1hSRnj8v8_dv11HpDDayRcDy7SVwjrvDr?usp=sharing) and download the desired checkpoint. Paths are relative to the shared folder.

| Seed | Baseline (640) | Higher resolution (960) |
|---|---|---|
| 42 | `snow_baseline_42/weights/best.pt` | `snow_improved_42/weights/best.pt` |
| 123 | `snow_baseline_123/weights/best.pt` | `snow_improved_123/weights/best.pt` |
| 2026 | `snow_baseline_2026/weights/best.pt` | `snow_improved_2026/weights/best.pt` |

For the [Colab demo](notebooks/02_demo.ipynb), copy the 960 checkpoint for seed 42 to `MyDrive/car_detection/runs/snow_improved_42/weights/best.pt` or edit the notebook's `weights` path to match its location.

## Training and artifacts

Training used Colab Tesla T4, Python 3.13.18, Ultralytics 8.4.247 and PyTorch 2.14.1 with CUDA 13.0. Final inference used CPU. Install [model dependencies](requirements.txt) in a compatible environment. For each pair of SIZE (640 or 960) and SEED (42, 123 or 2026), set NAME to the corresponding [experiment log](experiment_log.csv) entry. For example, from the repository root in Bash:

```bash
python -m pip install -r requirements.txt
yolo detect train model=yolov8n.pt data="$PWD/dataset/data.yaml" imgsz=640 epochs=100 batch=16 seed=42 device=0 project="$PWD/runs" name=snow_baseline_42
```

Use each run's best.pt. Training and evaluation resolution changed together. The original Colab archive used train/images and valid/images with the same data in a different layout.

- [Colab notebook](notebooks/01_training.ipynb) preserves the original cell order without outputs. It spans multiple sessions and assumes Drive archives and Colab packages including pandas and matplotlib. Review sections individually. Do not run all cells to reproduce saved scores.
- [One-cell demo](notebooks/02_demo.ipynb) accepts a new image in Colab after dependency installation and [checkpoint setup](#trained-model-weights).
- [Training records](results/training/README.md) include 600 epochs, six parameter files, loss curves, confusion matrices and precision-recall plots. [SHA-256 checksums](results/training/weights.sha256) identify the external checkpoints. In the experiment log, val_precision, val_recall and val_map50_95 for fine-tuning refer to the peak validation AP50 epoch.
- [Validation results](results/analysis/validation_all_runs.csv) use best.pt. The experiment log uses fractions, while the run summaries use percentages. Peak epoch metrics and checkpoint results can differ. Blank fields indicate unavailable or inapplicable values.
- Preliminary validation AP@0.50 peaked at 4.59% on the initial training set, 25.53% on parking footage and 59.20% on Snow for seed 42. Original COCO weights achieved 65.11% at 640 and 69.83% at 960 without fine-tuning. These pilot results informed training data selection.

## Initial training dataset citation

```bibtex
@misc{cars-detection-zgbad_dataset,
  title = {cars detection Dataset},
  type = {Open Source Dataset},
  author = {{New Workspace}},
  howpublished = {\url{https://universe.roboflow.com/new-workspace-7ngm4/cars-detection-zgbad}},
  url = {https://universe.roboflow.com/new-workspace-7ngm4/cars-detection-zgbad},
  journal = {Roboflow Universe},
  publisher = {Roboflow},
  year = {2021},
  month = nov,
  note = {visited on 2026-12-18}
}
```
