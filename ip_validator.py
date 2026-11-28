import ipaddress
try:
    ip = input("Enter  target ip:")
    address = ipaddress.ip_address(ip)
    print("[+] Valid IP:", address)
except ValueError:
    print("[Error] invalid ip address.")
finally:
    print("[*] validation completed.")