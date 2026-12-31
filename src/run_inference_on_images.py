# Run YOLOv11-Pose inference on a folder of images and save keypoints
# Use this after exporting the model or with the local ultralytics model

import os
import json
from pathlib import Path

def run_on_folder(image_folder, output_json="results/keypoints.json"):
    """
    Placeholder for running inference.
    In practice you would load the model (ultralytics or exported AI Hub model)
    and process each image.
    """
    os.makedirs("results", exist_ok=True)
    image_folder = Path(image_folder)
    results = []

    for img_path in image_folder.glob("*.jpg"):
        # Here you would run the model and get keypoints
        # Example structure:
        results.append({
            "image": str(img_path.name),
            "keypoints": []  # fill with model output
        })

    with open(output_json, "w") as f:
        json.dump(results, f, indent=2)
    print(f"Saved results to {output_json}")

if __name__ == "__main__":
    # Change this path to your extracted dataset images
    run_on_folder("data/mma_pose/images")
