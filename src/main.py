import sys
from src.cli.menus import (
    show_main_menu,
    show_conversion_menu,
    change_export_folder,
    modify_texture_patterns
)
from src.gui.file_dialogs import select_file_or_archive
from src.config.storage import get_export_path
from src.conversion.core import convert_single_image
from src.conversion.archive_handlers import process_normal_spec_archive
from src.cli.console import clear_screen, warning, error, success


def main():
    while True:
        show_main_menu()
        choice = input("Choose an option (1–4): ").strip()

        if choice == "1":
            change_export_folder()

        elif choice == "2":
            mode = show_conversion_menu()

            # ────────────────────────────────
            # Allow multiple selection
            selected = select_file_or_archive(multiple=True)
            # ────────────────────────────────

            if not selected:
                continue

            # make sure we always work with a list
            files = selected if isinstance(selected, list) else [selected]

            export_base = get_export_path()

            processed = 0
            skipped = 0

            if mode == "1":
                for path in files:
                    if not path.lower().endswith((".png", ".jpg", ".jpeg", ".tga")):
                        warning(f"Skipped (not an image): {path}")
                        skipped += 1
                        continue
                    convert_single_image(path, export_base)
                    processed += 1

            elif mode == "2":
                for path in files:
                    path_lower = path.lower()
                    if not path_lower.endswith((".zip", ".rar")):
                        warning(f"Skipped (not .zip/.rar): {path}")
                        skipped += 1
                        continue

                    process_normal_spec_archive(path, export_base)
                    processed += 1

            else:
                warning("Invalid mode selected")
                input("\nPress Enter...")
                continue

            msg = f"Finished: {processed} file(s) processed"
            if skipped > 0:
                msg += f", {skipped} skipped"
            success(msg)
            input("\nPress Enter to continue...")

        elif choice == "3":
            modify_texture_patterns()
            input("\nPress Enter to continue...")

        elif choice == "4":
            clear_screen()
            success("Goodbye!")
            sys.exit(0)

        else:
            warning("Invalid choice")
            input("\nPress Enter...")

# ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
        sys.exit(130)
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)