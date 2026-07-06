from pathlib import Path
import hashlib


def calculate_hash(file_path: Path) -> str | None:
    """
    Calculate the SHA-256 hash of a file.

    Returns:
        str: SHA-256 hash if successful.
        None: If the file could not be hashed.
    """

    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)

        return sha256.hexdigest()

    except Exception as e:
        print(f"Error hashing {file_path}: {e}")
        return None