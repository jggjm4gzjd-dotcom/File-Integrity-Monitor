import hashlib
import json
import os


def calculate_hash(file_path):
    with open(file_path, "rb") as file:
        file_data = file.read()

    return hashlib.sha256(file_data).hexdigest()


def main():
    print("=" * 45)
    print("          FILE INTEGRITY MONITOR")
    print("=" * 45)

    file_path = input("Enter the path of the file to check: ")

    try:
        file_hash = calculate_hash(file_path)

    except FileNotFoundError:
        print()
        print("❌ ERROR: File not found.")
        print("Please check the filename and try again.")
        return

    except IsADirectoryError:
        print()
        print("❌ ERROR: You entered a folder, not a file.")
        return

    except PermissionError:
        print()
        print("❌ ERROR: Permission denied.")
        print("The program cannot access this file.")
        return

    baseline_file = "baseline.json"

    print()
    print("SHA-256 Hash:")
    print(file_hash)
    print("-" * 45)

    if os.path.exists(baseline_file):

        try:
            with open(baseline_file, "r") as file:
                baseline_data = json.load(file)

        except (json.JSONDecodeError, KeyError):
            print("❌ ERROR: Baseline file is invalid or corrupted.")
            return

        baseline_path = baseline_data["file_path"]
        baseline_hash = baseline_data["hash"]

        if file_path != baseline_path:
            print("⚠️ This baseline belongs to a different file.")
            print(f"Baseline file: {baseline_path}")
            print(f"Selected file: {file_path}")
            print()
            print("Delete baseline.json to create a new baseline.")
            return

        if file_hash == baseline_hash:
            print("✅ File is unchanged.")
            print("Integrity Status: VERIFIED")

        else:
            print("⚠️ WARNING: File has been modified.")
            print("Integrity Status: CHANGE DETECTED")
            print()
            print("Original Hash:")
            print(baseline_hash)
            print()
            print("Current Hash:")
            print(file_hash)

    else:
        baseline_data = {
            "file_path": file_path,
            "hash": file_hash
        }

        with open(baseline_file, "w") as file:
            json.dump(baseline_data, file, indent=4)

        print("✅ No existing baseline found.")
        print("✅ New baseline created.")
        print("Integrity Status: BASELINE ESTABLISHED")

    print("=" * 45)


if __name__ == "__main__":
    main()
