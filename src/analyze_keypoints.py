"""
Analyze keypoints from MMA Fighter Pose Estimation Dataset.
Extracts simple metrics: guard height, stance width, balance.
"""
import os
import json
import numpy as np
from pathlib import Path

def compute_metrics(keypoints):
    """Compute guard height and stance width from COCO keypoints."""
    # COCO order: 0 nose, 5 left_shoulder, 6 right_shoulder,
    # 9 left_wrist, 10 right_wrist, 11 left_hip, 12 right_hip,
    # 13 left_knee, 14 right_knee
    kp = np.array(keypoints)
    if len(kp) < 17:
        return None
    left_guard = np.linalg.norm(kp[9] - kp[5]) if kp[9,2] > 0.3 and kp[5,2] > 0.3 else None
    right_guard = np.linalg.norm(kp[10] - kp[6]) if kp[10,2] > 0.3 and kp[6,2] > 0.3 else None
    stance = np.linalg.norm(kp[13] - kp[14]) if kp[13,2] > 0.3 and kp[14,2] > 0.3 else None
    return {
        "left_guard": float(left_guard) if left_guard else None,
        "right_guard": float(right_guard) if right_guard else None,
        "stance_width": float(stance) if stance else None,
    }

def main():
    print("Metrics script ready. Point it at the dataset images after running inference.")
    print("Dataset release: https://github.com/Edatum/yolov11-pose-mma-snapdragon/releases/tag/dataset-v1")

if __name__ == "__main__":
    main()
