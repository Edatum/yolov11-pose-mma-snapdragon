# YOLOv11-Pose: Quantization and On-Device Inference on Snapdragon

Intermediate project on inference and quantization with **YOLOv11-Pose** for pose estimation. Focused on sports analysis (MMA/UFC) and prepared to run on Snapdragon SoCs.

## Objective

Export the YOLOv11-Pose model (YOLO11n-pose), quantize it to INT8 with Qualcomm AI Hub, and profile it on Snapdragon devices to measure latency, size, and keypoint quality.

## What I Did

- Exported the base model with `qai-hub-models`.
- Applied w8a8 quantization (weights and activations in INT8).
- Compared size (from ~11.1 MB to ~3.6 MB).
- Profiled on a Snapdragon device via AI Hub Workbench.
- Documented decisions following the analysis method (model radiography, visual verification of main keypoints).

## How to Run

```bash
pip install -r requirements.txt
qai-hub-models install yolov11_pose
qai-hub configure --api_token YOUR_TOKEN

# Local demo
python -m qai_hub_models.models.yolov11_pose.demo

# Export + quantization
python -m qai_hub_models.models.yolov11_pose.export --quantize w8a8
```

## Approximate Results

| Version | Size    | Latency (approx) | Notes                          |
|---------|---------|------------------|--------------------------------|
| FP32    | 11.1 MB | Higher           | Base                           |
| w8a8    | ~3.6 MB | Better           | Good balance for mobile        |
| w8a16   | ~5.8 MB | Intermediate     | More precision on keypoints    |

Main keypoints (shoulders, elbows, wrists, hips) stay good after quantization. Can be used on fight or training videos to analyze stance or movements.

## Possible Metrics from Keypoints (UFC/MMA)

Even without real fight videos yet, these are metrics you can calculate once the model is running:

- **Guard height**: Distance from wrist to shoulder. Higher value = higher guard.
- **Stance width**: Distance between both ankles or hips. Wider stance = more stability.
- **Punch distance**: Distance between wrist and the opponent's head/shoulder when the arm extends.
- **Head movement**: Change in head keypoint position between frames. Useful to see slips or ducks.
- **Balance**: Ratio of shoulder width vs hip width, or vertical alignment of head over hips.
- **Attack readiness**: How extended the arms are and how open the guard is before a strike.

These can be computed frame by frame after running YOLOv11-Pose. The quantized model makes it feasible to process video on a Snapdragon phone.

## Files

- `notebooks/01_export_quantize_profile.ipynb` — Notebook with the steps.
- `src/inference_demo.py` — Example script.

## Model License

YOLOv11-Pose is under AGPL-3.0. Export is done through AI Hub because the quantized model cannot be distributed directly due to licensing restrictions.

---

Eduardo Santos Flores  
AI and Data Analytics Student  
Tijuana, Baja California
