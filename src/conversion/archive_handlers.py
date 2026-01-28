import os
import tempfile
import zipfile
from pathlib import Path
from typing import Optional

try:
    import rarfile
    RAR_SUPPORT = True
except ImportError:
    RAR_SUPPORT = False

from ..models.texture_patterns import TexturePatterns
from ..cli.console import info, success, warning, error, header
from .core import convert_single_image

def process_normal_spec_archive(archive_path: str, export_base_dir: str):
    """
    Extract archive -> Look for Normal/Color/Roughness Textures -> Convert them
    """
    archive_name = Path(archive_path).stem
    export_dir = os.path.join(export_base_dir, archive_name)

    header(f"Processing archive: {archive_name}")

    patterns = TexturePatterns.get_instance()

    with tempfile.TemporaryDirectory() as tmp_dir:
        try:
            if archive_path.lower().endswith(".zip"):
                with zipfile.ZipFile(archive_path, "r") as z:
                    z.extractall(tmp_dir)
            elif archive_path.lower().endswith(".rar") and RAR_SUPPORT:
                with rarfile.RarFile(archive_path) as r:
                    r.extractall(tmp_dir)
            else:
                error("Unsupported archive format or missing rarfile module")
                return

            extracted_files = [f for f in os.listdir(tmp_dir) if Path(f).suffix.lower() in {".png", ".jpg", ".jpeg", ".tga"}]

            found_any = False
            for role, substrings in patterns.items():
                for substr in substrings:
                    match = next((f for f in extracted_files if substr.lower() in f.lower()), None)
                    if match:
                        full_path = os.path.join(tmp_dir, match)
                        convert_single_image(full_path, export_dir)
                        found_any = True
                        break

            if not found_any:
                warning("No matching textures found in archive")

            success(f"Finished processing archive → {export_dir}")

        except Exception as e:
            error(f"Archive processing failed: {e}")