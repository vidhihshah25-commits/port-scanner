#!/usr/bin/env python3
import socket
import argparse
import json
import threading
from concurrent.futures import ThreadPoolExecutor

SERVICE_MAP = {
    22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS",
    445: "SMB", 3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL",
    6379: "Redis", 8080: "HTTP-Proxy", 8443: "HTTPS-Alt",
}

def scan_port(host, port, timeout):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            result = s.connect_ex((host, port))
            if result == 0:
                service = SERVICE_MAP.get(port, "Unknown")
                return port, "open", service
    except:
        pass
    return port, "closed", ""

def scan_range(host, start, end, timeout, threads):
    results = []
    ports = range(start, end + 1)
    with ThreadPoolExecutor(max_workers=threads) as executor:
        futures = {executor.submit(scan_port, host, p, timeout): p for p in ports}
        for future in futures:
            result = future.result()
            if result[1] == "open":
                results.append(result)
    return sorted(results)

def main():
    parser = argparse.ArgumentParser(description="TCP port scanner")
    parser.add_argument("host", help="Target hostname or IP")
    parser.add_argument("-p", "--ports", default="1-1024", help="Port range (e.g. 1-1000 or 22,80,443)")
    parser.add_argument("--timeout", type=float, default=1.0, help="Connection timeout (seconds)")
    parser.add_argument("--threads", type=int, default=100, help="Thread count")
    parser.add_argument("--json", help="Output to JSON file")
    args = parser.parse_args()

    if "," in args.ports:
        ports = [int(p) for p in args.ports.split(",")]
        start, end = min(ports), max(ports)
    elif "-" in args.ports:
        parts = args.ports.split("-")
        start, end = int(parts[0]), int(parts[1])
    else:
        start = end = int(args.ports)

    print(f"Scanning {args.host} ports {start}-{end}...\n")
    results = scan_range(args.host, start, end, args.timeout, args.threads)

    print(f"{'PORT':<10} {'STATE':<8} {'SERVICE'}")
    for port, state, service in results:
        print(f"{port}/tcp  {state:<8} {service}")

    if not results:
        print("No open ports found.")

    if args.json:
        with open(args.json, "w") as f:
            json.dump(results, f)
        print(f"\nResults saved to {args.json}")

if __name__ == "__main__":
    main()
