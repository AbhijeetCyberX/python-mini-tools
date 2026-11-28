from collections import Counter
import re
try:
    with open("auth.log", "r") as file:
        logs = file.readline()
    ip_list = []
    for line in logs:
        match = re.search(
            r"failed password for .* from([\d.]+)",
            line
        )
        if match:
            ip_list.append(match.group(1))
    results = Counter(ip_list)
    for ip, attempts in results.items():
        if attempts >=5:
            print("[ALERT] Suspicious IP:",ip)
            print("[ALERT] failed attempts:",attempts)
    else:
        print("[Error] Authentication log not found.")
except FileNotFoundError:
    print("[Error] Authentication log not found.")
except PermissionError:
    print("[Error] can not  acess the log file.")
finally:
    print("[*] logs analysis completed.")