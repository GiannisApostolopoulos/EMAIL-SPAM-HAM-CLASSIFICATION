
from src.config import RAW_FILES_PATH, ZIPFILES_PATH
import bz2
from bz2 import decompress
from pathlib import Path
import os
import tarfile


# def extract_content(zip_dir, filename: str | Path, dest_path: Path | str):
#     filepath = os.path.join(zip_dir, filename)
#     new_name = str(filename).strip('.bz2')
#     newfilepath = os.path.join(dest_path, new_name)
#     with open(newfilepath, 'wb') as new_file, bz2.BZ2File(filepath, 'rb') as file:
#         for data in iter(lambda: file.read(100 * 1024), b''):
#             new_file.write(data)


def extract_content(zip_dir, filename: str | Path, dest_path: Path | str):
    fullpath = Path(zip_dir) / filename
    file = tarfile.open(fullpath)
    file.extractall(dest_path)
    file.close()



if __name__ == "__main__":
    for file in os.listdir(ZIPFILES_PATH):
        extract_content(ZIPFILES_PATH, file, RAW_FILES_PATH)