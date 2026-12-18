# Error review for seed 42

Selected examples illustrate possible failure modes. They do not estimate prevalence. Counts show false positives / missed cars at confidence 0.20 and IoU 0.50. Examples 5 and 12 show similar scenes.

| Example | Observation | 640 FP / FN | 960 FP / FN |
|---|---|---|---|
| [1](5271612807684237361_comparison.jpg) | Distant rows of parked cars | 2 / 10 | 3 / 11 |
| [2](5271612807684237386_comparison.jpg) | Elevated viewpoint and small cars | 0 / 12 | 1 / 11 |
| [3](5271612807684237363_comparison.jpg) | Distant roadside vehicles | 1 / 10 | 2 / 8 |
| [4](5271612807684237355_comparison.jpg) | Glare and edge truncation | 2 / 9 | 2 / 7 |
| [5](2026-12-17_15-02-08_amangeldy_IN_comparison.jpg) | Overlapping boxes near cropped cars | 3 / 6 | 9 / 2 |
| [6](5271612807684237359_comparison.jpg) | Dense traffic at different distances | 2 / 7 | 6 / 4 |
| [7](5271612807684237515_comparison.jpg) | Tree occlusion and background clutter | 4 / 1 | 6 / 0 |
| [8](no3_comparison.jpg) | False alarms on wall | 0 / 0 | 2 / 0 |
| [9](no2_comparison.jpg) | False alarm near snowy curb | 1 / 0 | 0 / 0 |
| [10](2026-12-17_15-18-38_ryskulova_IN_comparison.jpg) | More distant cars detected at 960 | 2 / 7 | 2 / 2 |
| [11](5271612807684237364_comparison.jpg) | Crowded traffic | 3 / 9 | 4 / 5 |
| [12](2026-12-17_15-09-00_amangeldy_IN_comparison.jpg) | Partial vehicles and overlapping boxes | 1 / 5 | 5 / 2 |
