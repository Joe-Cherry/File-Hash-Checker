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
        short_hash = file_hash[:16] + "..."
        print(f"SHA-256   : {short_hash}")
    else:
        print("SHA-256   : N/A")


    print(f"Status    : {status}")
    print("=" * 60)
    print()

    """
    short_hash is a truncated version of the full hash for display purposes
    The function prints a formatted report for each file, including its name, location, hash (if available), and processing status.
    """