import os
import shutil
import sys

# ensure fluke binary exists
fluke_path = shutil.which("fluke")

if fluke_path is None:

    fluke_package_dir = "/storage/fl-lab/fluke_package"

    os.system(
        f"{sys.executable} -m pip install -e {fluke_package_dir}"
    )

    fluke_path = shutil.which("fluke")

print("FLuKE binary:", fluke_path)
print("Environment ready.")
