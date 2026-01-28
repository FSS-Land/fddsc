import os
from datetime import datetime
from .colors import C


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def timestamp() -> str:
    """Current time in HH:MM:SS"""
    return datetime.now().strftime("%H:%M:%S")


def success(msg: str):
    print(f"{C.OKGREEN}[{timestamp()}] {msg}{C.ENDC}")


def info(msg: str):
    print(f"{C.OKCYAN}[{timestamp()}] {msg}{C.ENDC}")


def warning(msg: str):
    print(f"{C.WARNING}{msg}{C.ENDC}")


def error(msg: str):
    print(f"{C.FAIL}{msg}{C.ENDC}")


def header(msg: str):
    print(f"\n{C.HEADER}{C.BOLD}{msg}{C.ENDC}\n")