# YOLOv11-Pose for UFC/MMA: Quantization and On-Device Inference on Snapdragon

**Author:** Eduardo Santos Flores  
AI and Data Analytics Student | Tijuana, B.C.

## Project Summary

I wanted to see if YOLOv11-Pose still works well after quantizing it to INT8 so it can run on a Snapdragon phone. I used the MMA Fighter Pose Estimation Dataset because it has real UFC stand-up images with keypoints. The goal was to measure the size and quality trade-off and leave the code ready to calculate simple metrics like guard height and stance width.

## Radiography

The base model is YOLO11n-pose. It is 11.1 MB in FP32. After w8a8 quantization it drops to about 3.6 MB. The main keypoints I care about for sports (shoulders, elbows, wrists, hips) stay usable. Hands and face points are more sensitive to quantization.

## What I Did

- Exported the model with qai-hub-models
- Applied w8a8 quantization
- Profiled it on Snapdragon through AI Hub Workbench
- Added scripts to load the UFC dataset and compute basic keypoint metrics
- Documented the size comparison and the decisions

## Data Audit

- Dataset: MMA Fighter Pose Estimation Dataset, V2 (Faisal, Hasan, 2026)
- About 5,109 images from 20 UFC fights, stand-up only
- 17 COCO-style keypoints per fighter, YOLO pose format
- Scope is limited to stand-up striking. Ground grappling is not included.
- All size numbers come from the AI Hub model card. No invented latency or accuracy numbers.

## Results

| Version | Size    | Notes                          |
|---------|---------|--------------------------------|
| FP32    | 11.1 MB | Base model                     |
| w8a8    | ~3.6 MB | Best balance for mobile        |
| w8a16   | ~5.8 MB | More precision on keypoints    |

The size reduction with w8a8 is large. In visual checks the main body points do not move much after quantization.

## Decisions

I chose w8a8 because the file gets much smaller and the main body points stay good enough for stance and guard analysis. If the goal was maximum precision on the hands I would test w8a16.

## Limitations

- The dataset only covers stand-up. Ground positions are out of scope.
- I did not run a full accuracy comparison (OKS or PCK) between FP32 and w8a8 on the whole test set.
- Latency depends on the specific Snapdragon device. I did not record a final number here because it changes with the target.
- This is a pipeline and trade-off analysis, not a finished fight analysis tool.

## Conclusion

YOLOv11-Pose quantizes cleanly to w8a8 for Snapdragon. The model gets much smaller and the main keypoints remain usable for UFC/MMA pose analysis. The scripts and the dataset release make it possible to go further and measure guard height or stance width on real fight images.

---

**Repo:** https://github.com/Edatum/yolov11-pose-mma-snapdragon  
**Dataset release:** https://github.com/Edatum/yolov11-pose-mma-snapdragon/releases/tag/dataset-v1  
**Citation:** Faisal, Hasan (2026), “MMA Fighter Pose Estimation Dataset: Keypoint-Annotated UFC Stand-Up Combat Images for Computer Vision”, Mendeley Data, V2, doi: 10.17632/c456bnk8bm.2
