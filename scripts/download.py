import os
import zipfile
import urllib.request

FILE_DIR = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(FILE_DIR)
DATA_DIR = os.path.join(PARENT_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

URL = "https://data.nasa.gov/docs/legacy/CMAPSSData.zip"
ZIP_PATH = os.path.join(DATA_DIR, "CMAPSSData.zip")

def download():
    if os.path.exists(os.path.join(DATA_DIR, "train_FD001.txt")):
        print("Data already downloaded.")
        return

    print("Downloading CMAPSS dataset...")
    try:
        urllib.request.urlretrieve(URL, ZIP_PATH)
        with zipfile.ZipFile(ZIP_PATH, "r") as z:
            z.extractall(DATA_DIR)
        os.remove(ZIP_PATH)
        print("Done. Files extracted to data/")
    except Exception as e:
        print(f"Automatic download failed: {e}")
        print("\nManual download instructions:")
        print("1. Go to: https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data")
        print("2. Download CMAPSSData.zip")
        print("3. Extract contents into the data/ folder")
        print("4. You should have: train_FD001.txt, test_FD001.txt, RUL_FD001.txt")


if __name__ == "__main__":
    download()