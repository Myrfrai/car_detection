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

## Experiment design

Start each run from the original COCO-pretrained `yolov8n.pt`. Pair seeds 42, 123 and 2026 across resolutions. Keep 100 epochs, batch size 16 and the remaining training defaults fixed. The Colab archive used `valid/images` for validation. The repository uses `images/val` with identical files.

## Validation results

| Model | Input | mAP@0.5 |
| --- | ---: | ---: |
| Initial fine-tuning | 640 | 4.59% |
| Parking fine-tuning | 640 | 25.53% |
| Snow fine-tuning | 640 | 59.20% |
| COCO weights without fine-tuning | 640 | 65.11% |
| COCO weights without fine-tuning | 960 | 69.83% |

Fine-tuned rows show peak validation mAP@0.5 across epochs for seed 42. The pretrained rows use direct validation with COCO class 2 and matching label IDs. Snow performed best among the three training sets, but the original weights still scored higher at 640. These preliminary results do not establish the effect of resolution after fine-tuning.

The [experiment log](experiment_log.csv) stores metrics as fractions. For fine-tuning, precision, recall and mAP@0.5:0.95 refer to the peak mAP@0.5 epoch. For direct validation they refer to the reported evaluation. A blank field means unavailable or inapplicable. The batch status records submission to the sequential Colab loop. Final evaluation will use the same checkpoint selection rule for all six runs and report mean and standard deviation across seeds.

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
