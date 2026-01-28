from ..config.storage import get_export_path, save_export_path
from ..gui.file_dialogs import select_file_or_archive, select_folder
from ..conversion.core import convert_single_image
from ..conversion.archive_handlers import process_normal_spec_archive
from .console import clear_screen, header, info, success, warning, error
from ..models.texture_patterns import TexturePatterns


def show_main_menu():
    clear_screen()
    path = get_export_path()
    header("FDDSC - Fivem DDS Converter")
    print("Convert images / archives to DDS format for GTA/FiveM textures\n")
    print(f"Current export folder: {path}")
    print()
    print("  1)  Change export folder")
    print("  2)  Convert textures")
    print("  3)  Customize texture name patterns")
    print("  4)  Exit")
    print()


def show_conversion_menu():
    clear_screen()
    header("Conversion Mode")
    print("  1) Single file / archive (default mode)")
    print("  2) Normal + Specular pack (Normal/Color/Roughness)")
    print()
    print("Enter mode (1 or 2): ", end="")
    return input().strip()


def change_export_folder():
    new_path = select_folder()
    if new_path:
        save_export_path(new_path)
        success(f"Export path updated to:\n  {new_path}")
    else:
        warning("No folder selected – keeping current path")


def modify_texture_patterns():
    patterns = TexturePatterns.get_instance()
    print("\nCurrent texture name patterns (case-insensitive substring match):")
    
    # Show current values
    for category, keywords in patterns.items():
        print(f"  {category:8} : {', '.join(keywords)}")

    print("\nEnter new values (comma separated) or press Enter to keep current\n")

    # Ask for each category
    for category, keywords in patterns.items():
        current = ", ".join(keywords)
        prompt = f"  {category.capitalize():10} :  "
        line = input(prompt).strip()
        if line:
            new_values = [x.strip() for x in line.split(",") if x.strip()]
            if new_values:  # only update if user actually entered something
                patterns[category] = new_values

    success("Texture search patterns updated")