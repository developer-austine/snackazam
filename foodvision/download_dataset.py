import requests
import zipfile
from pathlib import Path

data_path = Path("data")
image_data_path = data_path / "food101"

if image_data_path.is_dir():
    print(f"{image_data_path} directory already exists. Skipping download...")
else:
    # Download the data from github source "https://github.com/developer-austine/cs229ml_algo/raw/data_3/food-101.tar.gz"
    with open(data_path / "food101.zip", "wb") as f:
        print(f"Downloading dataset to {image_data_path}...")
        request = requests.get("https://github.com/developer-austine/cs229ml_algo/raw/data_3/food-101.tar.gz")
        f.write(request.content)


        with zipfile.ZipFile(data_path / "food101.zip", "r") as zip_ref:
            print(f"Extracting the dataset to {image_data_path}...")
            zip_ref.extractall(data_path)

