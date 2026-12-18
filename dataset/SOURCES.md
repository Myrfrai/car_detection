# Dataset sources

## Current training data

[Snowy-weather v3](https://universe.roboflow.com/weatherdetection/snowy-weather/dataset/3) by weatherdetection, Roboflow Universe, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Only the 805 original training images were eligible. Keep class 2 (car), change its ID to 0 and discard other annotations. Preserve image bytes and box coordinates. Sort JPG paths lexicographically and group by whether any car boxes remain. Select 475 of 763 positive frames and 25 of 42 negative frames. For each group of size N and sample size k, take zero-based indices `floor((i + 0.5) * N / k)` for i from 0 to k-1. Some frames share a video source.

Colab archive SHA-256: `691fd27552b3dd0b026c1bf32d92e8a81079f410c468572eaa2404070eb4ceb2`.

## Personal data

Validation and test use separate personal photos and annotations. The public dataset licenses below and above cover only the respective training sources.

## Earlier experiments

- [Parking lot detector v1](https://universe.roboflow.com/omic/parking-lot-detector-yfb4w/dataset/1) by OMIC, Roboflow Universe, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). 331 training images.
- [Cars detection v1](https://universe.roboflow.com/new-workspace-7ngm4/cars-detection-zgbad/dataset/1) by New Workspace, Roboflow Universe, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). All 350 train, 100 valid and 50 test images were used only for training in commit 4dc8a21.
