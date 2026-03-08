# Bug Bounty Recon

![Python](https://img.shields.io/badge/python-3.x-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active-success)
![Security Tool](https://img.shields.io/badge/category-security%20tool-red)

Bug Bounty Recon is a lightweight web reconnaissance tool designed for bug bounty hunting and CTF environments.

It performs endpoint discovery using wordlists with multithreading and safe rate limiting.

---

## Features

- Endpoint discovery using wordlists
- Multithreaded scanning
- Automatic HTTP/HTTPS detection
- Detection of sensitive endpoints
- Rate limiting between requests
- Progress bar during scans
- Export results to JSON

---

## Installation

Clone the repository:

git clone https://github.com/c0k3r0/bugbounty-recon.git

cd bugbounty-recon

Create a virtual environment:

python3 -m venv venv
source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

---

## Usage

python src/bbrecon.py \
-d example.com \
-w wordlists/endpoints.txt \
-t 1 \
-c 5 \
-H "Researcher"

---

## Example Output

[FOUND] http://target/index.php -> 200  
[FORBIDDEN] http://target/server-status -> 403

---

## Output

Results are saved in:

output/results.txt  
output/results.json

---

## Disclaimer

This tool is intended for educational purposes and authorized security testing only.

---

## Demo

![Bug Bounty Recon Demo](screenshots/demo.png)

---

## Roadmap

Future improvements planned for Bug Bounty Recon:

- JavaScript endpoint extraction
- Response size filtering
- Support for custom status codes
- Export results to CSV
- Improved progress statistics
- Recursive directory discovery

