from pathlib import Path


def scan_folder(folder_path):
    """
    Scan a folder and return a list of all files.
    """

    folder = Path(folder_path)

    if not folder.exists():
        print(f"Error: '{folder_path}' does not exist.")
        return []

    files = []

    for file in folder.rglob("*"):
        if file.is_file():
            files.append(file)

    return files

"""
rglob("*") reaches recursively, including subfolders
is_file() ignores directories
returns a list of Path objects
"""
