
import shutil
import os
from src.config import DATA_DIR, RAW_FILES_PATH


os.makedirs(DATA_DIR / "all_spam", exist_ok=True)
spam_subfolder = DATA_DIR / "all_spam"

os.makedirs(DATA_DIR / "all_ham", exist_ok=True)
ham_subfolder = DATA_DIR / "all_ham"

def file_check(root_dir):
    ose_files = []
    non_utf8 = []
    valid_files = []
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            path = os.path.join(root, file)
            if not os.path.isfile(path): continue
            try:
                with open(path, mode="r", encoding="utf-8") as f:
                    f.read()
            except OSError as ose:
                ose_files.append(path)
            except UnicodeDecodeError as ude:
                non_utf8.append(path)
            else:
                valid_files.append(path)
                if "spam" in os.path.basename(root).lower(): shutil.copy2(path, spam_subfolder)
                elif "ham" in os.path.basename(root).lower(): shutil.copy2(path, ham_subfolder)
    return (valid_files, ose_files, non_utf8)

if __name__ == "__main__":
    valid_files, ose_files, non_utf8 = file_check(RAW_FILES_PATH)
    print(f"Valid: {len(valid_files)}")
    print(f"OS errors: {len(ose_files)}")
    print(f"Non-UTF8: {len(non_utf8)}")

    if ose_files:
        print("\nFiles with OS errors:", ose_files)
    if non_utf8:
        print("\nNon-UTF8 files:", non_utf8)
