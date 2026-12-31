# YOLOv11-Pose: Quantization and On-Device Inference on Snapdragon

Intermediate project on inference and quantization with **YOLOv11-Pose** for pose estimation. Focused on sports analysis (MMA/UFC) and prepared to run on Snapdragon SoCs.

## Objective

Export the YOLOv11-Pose model (YOLO11n-pose), quantize it to INT8 with Qualcomm AI Hub, and profile it on Snapdragon devices to measure latency, size, and keypoint quality. Then apply it to UFC fight images to calculate simple metrics (guard height, stance width, etc.).

## What I Did

- Exported the base model with `qai-hub-models`.
- Applied w8a8 quantization (weights and activations in INT8).
- Compared size (from ~11.1 MB to ~3.6 MB).
- Profiled on a Snapdragon device via AI Hub Workbench.
- Added scripts to work with a real UFC pose dataset and calculate keypoint metrics.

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

### Using the UFC Dataset

The full dataset is available in the GitHub Release:

**[MMA Fighter Pose Estimation Dataset](https://github.com/Edatum/yolov11-pose-mma-snapdragon/releases/tag/dataset-v1)**

Citation:  
Faisal, Hasan (2026), “MMA Fighter Pose Estimation Dataset: Keypoint-Annotated UFC Stand-Up Combat Images for Computer Vision”, Mendeley Data, V2, doi: 10.17632/c456bnk8bm.2

1. Download the zip from the release above.
2. Place it in `data/mma_pose.zip`
3. Run:
   ```bash
   python src/download_dataset.py
   ```
4. Use the model on the images and calculate metrics with `src/analyze_keypoints.py`

## Approximate Results

| Version | Size    | Latency (approx) | Notes                          |
|---------|---------|------------------|--------------------------------|
| FP32    | 11.1 MB | Higher           | Base                           |
| w8a8    | ~3.6 MB | Better           | Good balance for mobile        |
| w8a16   | ~5.8 MB | Intermediate     | More precision on keypoints    |

## Possible Metrics from Keypoints (UFC/MMA)

- **Guard height**: Distance from wrist to shoulder.
- **Stance width**: Distance between hips.
- **Punch distance**: How far the wrist extends.
- **Head movement**: Change in head position between frames.

See `src/analyze_keypoints.py` for example functions.

## Files

- `notebooks/01_export_quantize_profile.ipynb` — Export and quantize.
- `notebooks/02_ufc_analysis.ipynb` — UFC analysis workflow.
- `src/download_dataset.py` — Prepare the dataset.
- `src/analyze_keypoints.py` — Calculate guard height and stance width.
- `src/run_inference_on_images.py` — Run on a folder of images.
- `src/inference_demo.py` — Simple demo.

## Model License

YOLOv11-Pose is under AGPL-3.0. Export is done through AI Hub because the quantized model cannot be distributed directly due to licensing restrictions.

---

Eduardo Santos Flores  
AI and Data Analytics Student  
Tijuana, Baja California
