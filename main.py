from scanner import scan_folder


def main():
    print("=" * 40)
    print("      File Hash Checker")
    print("=" * 40)

    folder_to_scan = "test_folder"

    files = scan_folder(folder_to_scan)

    print(f"\nFound {len(files)} file(s):\n")

    for file in files:
        print(file)


if __name__ == "__main__":
    main()