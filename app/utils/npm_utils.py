import subprocess
import os
import shutil

def download_dependency(name, version):
    tmp_dir = f"tmp/{name}_{version}"
    os.makedirs(tmp_dir, exist_ok=True)

    npm_path = shutil.which("npm")
    if not npm_path:
        raise RuntimeError("npm não encontrado. Verifique se o Node.js está instalado.")

    try:
        subprocess.run(
            [npm_path, "pack", f"{name}@{version}", "--silent", "--pack-destination", tmp_dir],
            check=True
        )
        return tmp_dir
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Erro ao baixar a dependência {name}@{version}: {e}")
