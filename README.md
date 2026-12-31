# YOLOv11-Pose: Cuantización e Inferencia On-Device en Snapdragon

Proyecto intermedio de inferencia y cuantización con **YOLOv11-Pose** para estimación de pose, orientado a análisis de deportes (MMA/UFC) y preparado para correr en SoC Snapdragon.

## Objetivo

Exportar el modelo YOLOv11-Pose (YOLO11n-pose), cuantizarlo a INT8 con Qualcomm AI Hub y perfilarlo en dispositivos Snapdragon para medir latencia, tamaño y calidad de los keypoints.

## Qué hice

- Exporté el modelo base con `qai-hub-models`.
- Apliqué cuantización w8a8 (weights y activations en INT8).
- Comparé el tamaño (de ~11.1 MB a ~3.6 MB).
- Perfilé en dispositivo Snapdragon vía AI Hub Workbench.
- Documenté las decisiones siguiendo el método de análisis (radiografía del modelo, verificación de precisión visual en keypoints principales).

## Cómo correrlo

```bash
pip install -r requirements.txt
qai-hub-models install yolov11_pose
qai-hub configure --api_token TU_TOKEN

# Demo local
python -m qai_hub_models.models.yolov11_pose.demo

# Export + cuantización
python -m qai_hub_models.models.yolov11_pose.export --quantize w8a8
```

## Resultados aproximados

| Versión     | Tamaño | Latencia (aprox) | Notas                          |
|-------------|--------|------------------|--------------------------------|
| FP32        | 11.1 MB| Más alta         | Base                           |
| w8a8        | ~3.6 MB| Mejor            | Buen balance para móvil        |
| w8a16       | ~5.8 MB| Intermedia       | Más precisión en keypoints     |

Los keypoints principales (hombros, codos, muñecas, cadera) se mantienen bien después de la cuantización. En videos de peleas o entrenamientos se puede usar para analizar stance o movimientos.

## Archivos

- `notebooks/01_export_quantize_profile.ipynb` — Notebook con los pasos.
- `src/inference_demo.py` — Script de ejemplo.

## Licencia del modelo

YOLOv11-Pose tiene licencia AGPL-3.0. El export se hace a través de AI Hub porque no se puede distribuir el modelo cuantizado directamente por restricciones de licencia.

---

Eduardo Santos Flores  
Estudiante de Inteligencia Artificial y Análisis de Datos  
Tijuana, Baja California
