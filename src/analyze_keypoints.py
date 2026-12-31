# Simple keypoint metrics for UFC/MMA images
# Assumes you have run the YOLOv11-Pose model and have keypoints

import numpy as np

def guard_height(keypoints):
    # keypoints: list of [x, y, conf] for 17 COCO points
    # 5=left shoulder, 6=right shoulder, 9=left wrist, 10=right wrist
    if len(keypoints) < 11:
        return None
    left_sh = np.array(keypoints[5][:2])
    right_sh = np.array(keypoints[6][:2])
    left_wr = np.array(keypoints[9][:2])
    right_wr = np.array(keypoints[10][:2])
    avg_shoulder = (left_sh + right_sh) / 2
    avg_wrist = (left_wr + right_wr) / 2
    return np.linalg.norm(avg_wrist - avg_shoulder)

def stance_width(keypoints):
    # 11=left hip, 12=right hip
    if len(keypoints) < 13:
        return None
    left_hip = np.array(keypoints[11][:2])
    right_hip = np.array(keypoints[12][:2])
    return np.linalg.norm(left_hip - right_hip)

def print_metrics(keypoints, label=""):
    gh = guard_height(keypoints)
    sw = stance_width(keypoints)
    print(f"{label} Guard height: {gh:.2f} | Stance width: {sw:.2f}")

# Example usage after inference
# print_metrics(keypoints_from_model, "Before quantization")
