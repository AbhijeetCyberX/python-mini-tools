import re
try:
    filename = input("Enter the file name:")
    with open(filename, "r") as file:
        content = file.read()
    flags = re.findall(r"flag\{.*?/}",content)
    if flags:
        for flag in flags:
            print("[+] flag Found:", flag)
    else:
        print("[-]No flag not found.")
except flag:
    print("[Error]permission denied.")
except PermissionError:
    print("[Error] permission denied")
except Exception as Error:
    print("[Error]", Error)
finally:
    print("[*] flag finder completed.")




