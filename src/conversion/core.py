from pathlib import Path
from PIL import Image
from ..cli.console import success, error


def convert_single_image(image_path: str, output_dir: str):
    """
    Convert one Image File to DDS (RGBA)
    """
    try:
        img = Image.open(image_path).convert("RGBA")
        stem = Path(image_path).stem
        out_path = Path(output_dir) / f"{stem}.dds"

        Path(output_dir).mkdir(parents=True, exist_ok=True)
        img.save(str(out_path), format="DDS")

        success(f"Converted: {stem} → {out_path}")
    except Exception as e:
        error(f"Failed to convert {image_path}: {e}")