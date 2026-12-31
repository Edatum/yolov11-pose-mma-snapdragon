# YOLOv11-Pose for UFC/MMA: Quantization and On-Device Inference on Snapdragon

**Author:** Eduardo Santos Flores  
AI and Data Analytics Student | Tijuana, B.C.

## Objective

I wanted to see if YOLOv11-Pose still works well after quantizing it to INT8 so it can run on a Snapdragon phone. I focused on UFC/MMA because the keypoints can show stance and guard.

## Radiography

The base model is YOLO11n-pose (11.1 MB in FP32). After w8a8 quantization it drops to about 3.6 MB. Main keypoints (shoulders, elbows, wrists, hips) stay usable for sports analysis.

## What I Did

- Exported the model with qai-hub-models
- Applied w8a8 quantization
- Profiled on Snapdragon through AI Hub
- Prepared scripts to use a real UFC pose dataset and calculate simple metrics (guard height, stance width)

## Results

| Version | Size    | Notes                          |
|---------|---------|--------------------------------|
| FP32    | 11.1 MB | Base model                     |
| w8a8    | ~3.6 MB | Best balance for mobile        |
| w8a16   | ~5.8 MB | More precision on keypoints    |

The size drops a lot with w8a8. In visual checks the main body points do not move much after quantization.

## Decisions

I chose w8a8 because the size reduction is big and the quality on the main body points is still good. If I needed more precision on the hands I would try w8a16.

## Dataset

I used the MMA Fighter Pose Estimation Dataset (Faisal, Hasan, 2026). It has keypoint-annotated images from UFC stand-up fights. The full zip is available in the GitHub release of this project.

## Conclusion

The quantized model is small enough and fast enough for a Snapdragon phone. With the UFC dataset I can measure things like guard height and stance width. That makes the project practical for sports analysis.

---

Repo: https://github.com/Edatum/yolov11-pose-mma-snapdragon  
Dataset release: https://github.com/Edatum/yolov11-pose-mma-snapdragon/releases/tag/dataset-v1
