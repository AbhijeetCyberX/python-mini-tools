import hashlib

try:
    filename = input("Enter the file path: ")

    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    print("[+] SHA-256 Hash:")
    print(sha256.hexdigest())

except FileNotFoundError:
    print("[Error] File not found.")

except PermissionError:
    print("[Error] Access denied.")

except IsADirectoryError:
    print("[Error] The provided path is a directory, not a file.")

except OSError as error:
    print(f"[Error] File operation failed: {error}")

finally:
    print("[*] Hashing check completed.")