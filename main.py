from scanner import scan_folder
from hasher import calculate_hash
from report import display_hash_result


def main():
    print("=" * 40)
    print("      File Hash Checker")
    print("=" * 40)

    folder_to_scan = "test_folder"

    files = scan_folder(folder_to_scan)

    print(f"\nFound {len(files)} file(s):\n")

    for file in files:
        
        file_hash = calculate_hash(file)

        if file_hash is None:
            display_hash_result(file, None, "Failed to Hash")
            continue

        display_hash_result(file, file_hash, "Hashed Successfully")


if __name__ == "__main__":
    main()