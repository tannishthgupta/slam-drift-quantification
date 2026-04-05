# Drift Quantification in SLAM using KITTI Dataset

## Overview

This project analyzes drift in SLAM (Simultaneous Localization and Mapping) systems by comparing estimated trajectories with ground truth using the KITTI dataset.

## 📁 Project Structure

```
slam-drift-quantification/
│
├── data/
│   ├── groundtruth/
│   │   ├── groundtruth_kitti_00.txt
│   │   ├── groundtruth_kitti_01.txt
│   │   └── groundtruth_kitti_02.txt
│   │
│   └── estimated/
│       ├── estimated_kitti_00.txt
│       ├── estimated_kitti_01.txt
│       └── estimated_kitti_02.txt
│
├── poses/
│   ├── 00.txt
│   ├── 01.txt
│   └── 02.txt
│
├── results/
│   ├── ape/
│   │   ├── ape_00_map.png
│   │   ├── ape_00_raw.png
│   │   ├── ape_01_map.png
│   │   ├── ape_01_raw.png
│   │   ├── ape_02_map.png
│   │   ├── ape_02_raw.png
│   │   ├── ATE_00.png
│   │   ├── ATE_01.png
│   │   └── ATE_02.png
│   │
│   ├── rpe/
│   │   ├── rpe_00_map.png
│   │   ├── rpe_00_raw.png
│   │   ├── rpe_01_map.png
│   │   ├── rpe_01_raw.png
│   │   ├── rpe_02_map.png
│   │   └── rpe_02_raw.png
│   │
│   ├── plots/
│   │   ├── plot_00.png
│   │   ├── plot_01.png
│   │   └── plot_02.png
│   │
│   └── results/
│       ├── results_00.zip
│       ├── results_01.zip
│       └── results_02.zip
│
├── src/
│   ├── seq_00.py
│   ├── seq_01.py
│   └── seq_02.py
│
├── README.md
└── .gitignore
```

## Key Features

* Motion-based drift simulation
* Absolute Pose Error (APE) implementation from scratch
* Validation using evo library
* Multi-sequence analysis (00, 01, 02)

## Methodology

1. Load KITTI ground truth poses
2. Generate synthetic estimated trajectories with drift
3. Align trajectories
4. Compute APE and RPE
5. Validate results using evo

## Results

| Sequence | APE (Custom) | APE (evo) |
| -------- | ------------ | --------- |
| 00       | 2.23         | 1.99      |
| 01       | 7.69         | 7.16      |
| 02       | 2.91         | 3.23      |

## Key Insights

* Drift increases in long straight trajectories
* Direction changes reduce accumulated error
* Proper alignment significantly affects evaluation

## Tools Used

* Python (NumPy, Matplotlib)
* evo (trajectory evaluation tool)
* KITTI dataset

## Future Work

* Incorporate rotation drift
* Use real SLAM outputs
* Apply advanced alignment methods

---
## Author
Tannishth Gupta