# Download and prepare the MMA Fighter Pose Estimation Dataset
# Dataset: https://data.mendeley.com/datasets/c456bnk8bm

import os
import urllib.request
import zipfile

DATASET_URL = "https://data.mendeley.com/public-files/datasets/c456bnk8bm/files/placeholder"  # Update with actual direct link if available
# Note: Mendeley usually requires manual download or API. Place the zip in data/ folder.

def prepare_dataset(zip_path="data/mma_pose.zip"):
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(zip_path):
        print("Download the dataset manually from:")
        print("https://data.mendeley.com/datasets/c456bnk8bm")
        print("Then place the zip file at data/mma_pose.zip")
        return
    with zipfile.ZipFile(zip_path, 'r') as z:
        z.extractall("data/mma_pose")
    print("Dataset extracted to data/mma_pose")

if __name__ == "__main__":
    prepare_dataset()
