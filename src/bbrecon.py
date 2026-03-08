#!/usr/bin/env python3

import requests
import time
import argparse
import concurrent.futures
import threading

# disable SSL warnings
requests.packages.urllib3.disable_warnings()

file_lock = threading.Lock()


def banner():
    print("===================================")
    print("        Bug Bounty Recon")
    print("===================================")
    print("Safe reconnaissance tool for bug bounty research")
    print("Developed by c0k3r0\n")


def get_target():
    target = input("Enter target domain (example.com): ")
    return target


def get_headers():
    user_agent = input("Enter your User-Agent (bug bounty identification): ")

    headers = {
        "User-Agent": user_agent
    }

    return headers


def detect_protocol(target, headers):

    https_url = f"https://{target}"
    http_url = f"http://{target}"

    print("\n[INFO] Detecting protocol...")

    try:
        response = requests.get(https_url, headers=headers, timeout=5, verify=False)
        print("[INFO] HTTPS detected")
        return "https"

    except requests.exceptions.RequestException:
        pass

    try:
        response = requests.get(http_url, headers=headers, timeout=5)
        print("[INFO] HTTP detected")
        return "http"

    except requests.exceptions.RequestException:
        pass

    print("[ERROR] Could not detect protocol")
    return None


def check_host(target, headers, protocol):

    url = f"{protocol}://{target}"

    print(f"\n[INFO] Checking target: {url}")

    try:
        response = requests.get(url, headers=headers, timeout=5)
        print(f"[INFO] HTTP Status Code: {response.status_code}")
        return True

    except requests.exceptions.RequestException as e:
        print("[ERROR] Connection failed:", e)
        return False


def load_wordlist(wordlist_path):

    endpoints = []

    try:
        with open(wordlist_path, "r") as file:

            for line in file:
                endpoint = line.strip()
                endpoints.append(endpoint)

        print(f"[INFO] Loaded {len(endpoints)} endpoints")

        return endpoints

    except FileNotFoundError:
        print("[ERROR] Wordlist file not found")
        return []


def sensitive_endpoints():

    return [
        ".git",
        ".git/config",
        ".env",
        "backup",
        "backup.zip",
        "backup.tar.gz",
        "config",
        "config.php",
        "debug",
        "admin",
        "phpinfo.php"
    ]


def scan_endpoint(target, endpoint, headers, delay, protocol):

    url = f"{protocol}://{target}/{endpoint}"

    try:
        response = requests.get(url, headers=headers, timeout=5)

        status = response.status_code

        if status == 200:
            print(f"[FOUND] {url} -> {status}")
            save_result(url, status)

        elif status == 403:
            print(f"[FORBIDDEN] {url} -> {status}")
            save_result(url, status)

        time.sleep(delay)

    except requests.exceptions.RequestException:
        pass


def scan_sensitive(target, headers, delay, protocol):

    print("\n[INFO] Checking sensitive endpoints...\n")

    endpoints = sensitive_endpoints()

    for endpoint in endpoints:
        scan_endpoint(target, endpoint, headers, delay, protocol)

    
def scan_target(target, endpoints, headers, delay, threads, protocol):

    print("\n[INFO] Starting endpoint scan...\n")

    with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as executor:

        futures = []

        for endpoint in endpoints:
            futures.append(
                executor.submit(scan_endpoint, target, endpoint, headers, delay, protocol)
            )

        for future in concurrent.futures.as_completed(futures):
            pass


def save_result(url, status):

    output_file = "../output/results.txt"

    with file_lock:
        with open(output_file, "a") as file:
            file.write(f"{url} -> {status}\n")


def parse_arguments():

    parser = argparse.ArgumentParser(
        description="Bug Bounty Recon - Safe endpoint discovery tool"
    )

    parser.add_argument(
        "-d",
        "--domain",
        required=True,
        help="Target domain (example.com)"
    )

    parser.add_argument(
        "-w",
        "--wordlist",
        required=True,
        help="Path to endpoint wordlist"
    )

    parser.add_argument(
        "-t",
        "--timeout",
        type=int,
        default=1,
        help="Delay between requests (seconds)"
    )

    parser.add_argument(
        "-H",
        "--header",
        required=True,
        help="Custom User-Agent for bug bounty identification"
    )

    parser.add_argument(
        "-c",
        "--concurrency",
        type=int,
        default=5,
        help="Number of concurrent threads (default: 5)"
    )

    return parser.parse_args()


def main():

    banner()

    args = parse_arguments()

    target = args.domain
    headers = {"User-Agent": args.header}
    delay = args.timeout
    threads = args.concurrency
    wordlist_path = args.wordlist

    print(f"\n[INFO] Target: {target}")
    print(f"[INFO] Wordlist: {wordlist_path}")
    print(f"[INFO] Delay: {delay}s")
    print(f"[INFO] Threads: {threads}")

    protocol = detect_protocol(target, headers)

    if not protocol:
        return

    alive = check_host(target, headers, protocol)

    if not alive:
        print("[ERROR] Target not reachable")
        return

    # primero endpoints críticos conocidos
    scan_sensitive(target, headers, delay, protocol)

    # luego wordlist completa
    endpoints = load_wordlist(wordlist_path)

    scan_target(target, endpoints, headers, delay, threads, protocol)


if __name__ == "__main__":
    main()