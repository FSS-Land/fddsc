import os
from pathlib import Path

APP_NAME = "FDDSC"
CONFIG_FILENAME = "config.txt"

def get_config_dir() -> Path:
    base = os.environ.get("LOCALAPPDATA", os.path.expanduser("~"))
    path = Path(base) / APP_NAME
    path.mkdir(exist_ok=True)
    return path


def get_export_path() -> str:
    config_file = get_config_dir() / CONFIG_FILENAME

    if config_file.is_file():
        return config_file.read_text(encoding="utf-8").strip()

    default = str(Path.home())
    config_file.write_text(default + "\n", encoding="utf-8")
    return default


def save_export_path(path: str):
    config_file = get_config_dir() / CONFIG_FILENAME
    config_file.write_text(path.strip() + "\n", encoding="utf-8")