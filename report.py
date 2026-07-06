from pathlib import Path


def display_hash_result(file: Path, file_hash: str | None, status: str) -> None:
    """
    Display the hash information for a single file.

    Args:
        file (Path): The file being processed.
        file_hash (str | None): The SHA-256 hash of the file, or None if hashing failed.
        status (str): Status of the file processing.
    """

    print("=" * 60)
    print(f"File Name : {file.name}")
    print(f"Location  : {file}")

    if file_hash is not None:
        print(f"SHA-256   : {file_hash}")
    else:
        print("SHA-256   : N/A")

    print(f"Status    : {status}")
    print("=" * 60)
    print()