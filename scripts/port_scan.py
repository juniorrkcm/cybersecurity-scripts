import socket

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        sock.close()
        return result == 0
    except Exception:
        return False

def main():
    target = input("Target IP or hostname: ")
    ports = [21, 22, 23, 25, 53, 80, 110, 443]

    print(f"\nScanning {target}...\n")

    for port in ports:
        if scan_port(target, port):
            print(f"[OPEN] Port {port}")
        else:
            print(f"[CLOSED] Port {port}")

if __name__ == "__main__":
    main()
